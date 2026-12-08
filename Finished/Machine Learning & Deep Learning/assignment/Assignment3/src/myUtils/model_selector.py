import numpy as np
from skopt.space import Real, Integer, Categorical
from skopt import gp_minimize
from skopt.utils import use_named_args
from sklearn.model_selection import cross_val_score, RandomizedSearchCV, StratifiedKFold
import json
import os
import logging
from . import logger_setter
from datetime import datetime
from . import constants


def select_best_model(pipe,
                     hparams,
                     X_train, 
                     y_train,
                     model_param_saved_path,
                     mode="Bayes", 
                     model_name="Model", 
                     cv=3, 
                     n_calls=20, 
                     n_initial_points=10, 
                     random_state=42, 
                     n_jobs=-1,
                     verbose=1):
    logger_setter.set_logger(log_dir=constants.LOG_DIR, 
                             log_name=f"model_selector/{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}",
                             log_level=logging.INFO)
    logging.info(f"Starting model selection for {model_name} with mode: {mode}")
    logging.info(f"Hyperparameters to optimize: {hparams}")
    logging.info(f"Training data shape: {X_train.shape}, {y_train.shape}")
    logging.info(f"Cross-validation folds: {cv}, Number of calls: {n_calls}, Initial points: {n_initial_points}")
    if mode == "Bayes":
        trial_counter = {'count': 0}

        def print_progress(res):
            current_best = min(res.func_vals)
            if np.isfinite(current_best) and current_best <= 0:
                logging.info(f"model: {model_name}, [{len(res.func_vals)}] Best score so far: {-current_best:.6f}")
            else:
                logging.info(f"model: {model_name}, [{len(res.func_vals)}] No valid score yet")
            logging.info(f"Current best parameters: {res.x_iters[np.argmin(res.func_vals)]}")
    
        def make_objective(pipe, X, y, cv):
            @use_named_args(hparams)
            def objective(**params):
                try:
                    trial_counter['count'] += 1
                    logging.info(
                        f"model: {model_name}, evaluating trial "
                        f"{trial_counter['count']}/{n_calls}, params={params}"
                    )
                    pipe.set_params(**params)
                    cv_obj = StratifiedKFold(n_splits=cv, shuffle=True, random_state=random_state)
                    scores = cross_val_score(pipe, X, y, cv=cv_obj, scoring='accuracy', n_jobs=n_jobs, verbose=verbose)
                    logging.info(
                        f"model: {model_name}, trial {trial_counter['count']} finished, "
                        f"mean_accuracy={np.mean(scores):.6f}"
                    )
                    return -np.mean(scores)
                except Exception:
                    logging.exception(f"Error evaluating parameters: {params}")
                    # Keep values finite to avoid crashing gp_minimize with inf/NaN targets.
                    return 1.0
            return objective
        
        logging.info(f"Starting Bayesian optimization for {model_name}...")
        result = None
        try:
            result = gp_minimize(
                func=make_objective(pipe, X_train, y_train, cv),
                dimensions=hparams,
                n_calls=n_calls,
                n_initial_points=n_initial_points,
                random_state=random_state,
                verbose=verbose,
                callback=[print_progress],
                n_jobs=n_jobs
            )
        except Exception as e:
            logging.error(f"Error during Bayesian optimization: {e}")
            raise e
        if result is None:
            raise RuntimeError("Bayesian optimization did not return a result.")
        func_vals = np.asarray(result.func_vals)
        valid_indices = np.where(np.isfinite(func_vals) & (func_vals <= 0))[0]
        if valid_indices.size == 0:
            raise RuntimeError(
                "Bayesian optimization failed: no valid trial completed. "
                "Check exception logs from objective() for root cause."
            )

        best_idx = valid_indices[np.argmin(func_vals[valid_indices])]
        best_x = result.x_iters[best_idx]
        best_fun = func_vals[best_idx]
        best_params = {dim.name: val for dim, val in zip(hparams, best_x)}
        logging.info(f"[{model_name}] Best hyperparameters: {best_params}")
        pipe.set_params(**best_params)
        pipe.fit(X_train, y_train)
        logging.info(f"[{model_name}] Best CV score: {-best_fun:.6f}")
    elif mode == "Random":
        logging.info(f"Starting random search for {model_name}...")
        search = RandomizedSearchCV(
            pipe, 
            hparams, 
            n_iter=n_calls, 
            cv=StratifiedKFold(n_splits=cv, shuffle=True, random_state=random_state), 
            scoring='accuracy', 
            random_state=random_state, 
            n_jobs=n_jobs,
            verbose=verbose)
        search.fit(X_train, y_train)
        best_params = search.best_params_
        pipe = search.best_estimator_
        logging.info(f"[{model_name}] Best hyperparameters: {best_params}")
        logging.info(f"[{model_name}] Best CV score: {search.best_score_:.6f}")
    else:
        logging.error(f"Unsupported optimization mode: {mode}")
        raise ValueError(f"Unsupported optimization mode: {mode}")
    logging.info(f"Saving best model parameters to {model_param_saved_path}...")
    os.makedirs(os.path.dirname(model_param_saved_path), exist_ok=True)
    with open(model_param_saved_path, 'w') as f:
        json.dump(best_params, f, indent=4)
    logging.info(f"Successfully saved best model parameters to {model_param_saved_path}.")
    return pipe, best_params