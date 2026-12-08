from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.svm import SVC as cpuSVC
from sklearn.ensemble import RandomForestClassifier
import os
import logging
import warnings
from datetime import datetime
import joblib
import numpy as np
import pandas as pd
from typing import cast
from scipy.stats import uniform, loguniform, randint

import myUtils.constants as constants
from myUtils import *


# High-throughput defaults for large-memory machines.
SEARCH_N_JOBS = 15
ESTIMATOR_N_JOBS = 2
VERBOSE = 0


def _configure_quiet_runtime():
    # Ensure child processes spawned by joblib also inherit warning policy.
    existing = os.environ.get("PYTHONWARNINGS", "")
    future_rule = "ignore::FutureWarning"
    if future_rule not in existing.split(","):
        os.environ["PYTHONWARNINGS"] = f"{existing},{future_rule}" if existing else future_rule

    warnings.filterwarnings("ignore", category=FutureWarning, module=r"distributed\.diagnostics\.rmm")
    warnings.filterwarnings("ignore", category=FutureWarning, module=r"rmm(\..*)?$")
    logging.getLogger("distributed").setLevel(logging.ERROR)
    logging.getLogger("rmm").setLevel(logging.ERROR)

_configure_quiet_runtime()
X_train_features, y_train, X_test, X_test_features = get_features()

def _timestamped_file_path(base_path: str, ext: str) -> str:
    stem = os.path.splitext(base_path)[0]
    return f"{stem}_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.{ext}"

def _save_model_and_submission(best_model, model_tag: str, submission_base_path: str, model_base_path: str):
    # CatBoost multiclass may return shape (n, 1); flatten for pandas column compatibility.
    test_preds = np.asarray(best_model.predict(X_test_features)).reshape(-1)
    test_im_names = X_test.apply(os.path.basename)
    output = pd.DataFrame({'im_name': test_im_names, 'label': test_preds})

    submission_path = _timestamped_file_path(submission_base_path, "csv")
    output.to_csv(submission_path, index=False)
    logging.info(f"{model_tag} predictions saved to {submission_path}")

    model_path = _timestamped_file_path(model_base_path, "joblib")
    joblib.dump(best_model, model_path)
    logging.info(f"Best {model_tag} model saved to {model_path}")

def train_svm():
    set_logger(log_dir=constants.LOG_DIR, 
               log_name=f"svm_training/{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}",
               log_level=logging.INFO)
    
    print()
    print("-"*32)
    logging.info("Starting SVM training...")
    
    pipe = Pipeline([
        ('scaler', StandardScaler()),
        ('svm', cpuSVC())
    ])
    
    hparams_random = {
        'svm__C': loguniform(1e-3, 1e3),
        'svm__gamma': loguniform(1e-4, 1e1),
        'svm__kernel': ['rbf'],
        'svm__class_weight': [None, 'balanced']
    }
    model_param_saved_path = os.path.join(constants.TRAINED_MODEL_PARAM_DIR, "svm_best_params.json")
    best_model, _ = select_best_model(
        model_name="SVM",
        pipe=pipe,
        hparams=hparams_random,
        X_train=X_train_features,
        y_train=y_train,
        cv=3,
        n_calls=30,
        n_initial_points=10,
        random_state=42,
        n_jobs=SEARCH_N_JOBS,
        model_param_saved_path=model_param_saved_path,
        mode="Random",
        verbose=VERBOSE
    )
    best_model = cast(Pipeline, best_model)
    _save_model_and_submission(
        best_model=best_model,
        model_tag="SVM",
        submission_base_path=constants.SUBMISSION_SVM_PATH,
        model_base_path=constants.BEST_SVM_MODEL_PATH
    )
    print("-"*32)

def train_rf():
    set_logger(log_dir=constants.LOG_DIR,
               log_name=f"rf_training/{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}",
               log_level=logging.INFO)
    
    print()
    print("-"*32)
    logging.info("Starting Random Forest training...")

    pipe = Pipeline([
        ('rf', RandomForestClassifier(random_state=42, n_jobs=ESTIMATOR_N_JOBS))
    ])

    hparams_random = {
        'rf__n_estimators': randint(200, 700),
        'rf__max_depth': [None, 10, 15, 20, 30],
        'rf__min_samples_split': randint(2, 16),
        'rf__min_samples_leaf': randint(1, 8),
        'rf__max_features': ['sqrt', 'log2', None],
        'rf__class_weight': [None, 'balanced']
    }

    model_param_saved_path = os.path.join(constants.TRAINED_MODEL_PARAM_DIR, "rf_best_params.json")
    best_model, _ = select_best_model(
        model_name="RF",
        pipe=pipe,
        hparams=hparams_random,
        X_train=X_train_features,
        y_train=y_train,
        cv=3,
        n_calls=30,
        n_initial_points=10,
        random_state=42,
        n_jobs=SEARCH_N_JOBS,
        model_param_saved_path=model_param_saved_path,
        mode="Random",
        verbose=VERBOSE
    )
    best_model = cast(Pipeline, best_model)
    _save_model_and_submission(
        best_model=best_model,
        model_tag="RF",
        submission_base_path=constants.SUBMISSION_RF_PATH,
        model_base_path=constants.BEST_RF_MODEL_PATH
    )
    print("-"*32)

def train_xgb():
    set_logger(log_dir=constants.LOG_DIR,
               log_name=f"xgb_training/{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}",
               log_level=logging.INFO)
    
    print()
    print("-"*32)
    logging.info("Starting XGBoost training...")

    try:
        from xgboost import XGBClassifier
    except ImportError as exc:
        raise ImportError("xgboost is not installed. Please install it first.") from exc

    pipe = Pipeline([
        ('xgb', XGBClassifier(
            objective='multi:softmax',
            eval_metric='mlogloss',
            random_state=42,
            n_jobs=ESTIMATOR_N_JOBS,
            tree_method='hist'
        ))
    ])

    hparams_random = {
        'xgb__n_estimators': randint(200, 800),
        'xgb__max_depth': randint(3, 10),
        'xgb__learning_rate': loguniform(0.01, 0.3),
        'xgb__subsample': uniform(0.6, 0.4),
        'xgb__colsample_bytree': uniform(0.6, 0.4),
        'xgb__min_child_weight': randint(1, 10),
        'xgb__gamma': loguniform(1e-8, 1.0)
    }

    model_param_saved_path = os.path.join(constants.TRAINED_MODEL_PARAM_DIR, "xgb_best_params.json")
    best_model, _ = select_best_model(
        model_name="XGB",
        pipe=pipe,
        hparams=hparams_random,
        X_train=X_train_features,
        y_train=y_train,
        cv=3,
        n_calls=30,
        n_initial_points=10,
        random_state=42,
        n_jobs=SEARCH_N_JOBS,
        model_param_saved_path=model_param_saved_path,
        mode="Random",
        verbose=VERBOSE
    )
    best_model = cast(Pipeline, best_model)
    _save_model_and_submission(
        best_model=best_model,
        model_tag="XGB",
        submission_base_path=constants.SUBMISSION_XGB_PATH,
        model_base_path=constants.BEST_XGB_MODEL_PATH
    )
    print("-"*32)

def train_lgbm():
    set_logger(log_dir=constants.LOG_DIR,
               log_name=f"lgbm_training/{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}",
               log_level=logging.INFO)

    print()
    print("-"*32)
    logging.info("Starting LightGBM training...")

    try:
        from lightgbm import LGBMClassifier
    except ImportError as exc:
        raise ImportError("lightgbm is not installed. Please install it first.") from exc

    pipe = Pipeline([
        ('lgbm', LGBMClassifier(
            objective='multiclass',
            random_state=42,
            n_jobs=ESTIMATOR_N_JOBS,
            verbosity=-1
        ))
    ])

    hparams_random = {
        'lgbm__n_estimators': randint(200, 900),
        'lgbm__num_leaves': randint(20, 200),
        'lgbm__learning_rate': loguniform(0.01, 0.2),
        'lgbm__max_depth': randint(3, 12),
        'lgbm__subsample': uniform(0.6, 0.4),
        'lgbm__colsample_bytree': uniform(0.6, 0.4),
        'lgbm__min_child_samples': randint(10, 120)
    }

    model_param_saved_path = os.path.join(constants.TRAINED_MODEL_PARAM_DIR, "lgbm_best_params.json")
    best_model, _ = select_best_model(
        model_name="LGBM",
        pipe=pipe,
        hparams=hparams_random,
        X_train=X_train_features,
        y_train=y_train,
        cv=3,
        n_calls=30,
        n_initial_points=10,
        random_state=42,
        n_jobs=SEARCH_N_JOBS,
        model_param_saved_path=model_param_saved_path,
        mode="Random",
        verbose=VERBOSE
    )
    best_model = cast(Pipeline, best_model)
    _save_model_and_submission(
        best_model=best_model,
        model_tag="LGBM",
        submission_base_path=constants.SUBMISSION_LGBM_PATH,
        model_base_path=constants.BEST_LGBM_MODEL_PATH
    )
    print("-"*32)

def train_catboost():
    set_logger(log_dir=constants.LOG_DIR,
               log_name=f"catboost_training/{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}",
               log_level=logging.INFO)
    
    print()
    print("-"*32)
    logging.info("Starting CatBoost training...")

    try:
        from catboost import CatBoostClassifier
    except ImportError as exc:
        raise ImportError("catboost is not installed. Please install it first.") from exc

    pipe = Pipeline([
        ('catboost', CatBoostClassifier(
            loss_function='MultiClass',
            random_seed=42,
            verbose=False,
            thread_count=ESTIMATOR_N_JOBS
        ))
    ])

    hparams_random = {
        'catboost__iterations': randint(300, 1200),
        'catboost__depth': randint(4, 10),
        'catboost__learning_rate': loguniform(0.01, 0.3),
        'catboost__l2_leaf_reg': loguniform(1.0, 20.0),
        'catboost__bagging_temperature': uniform(0.0, 1.0),
        'catboost__border_count': randint(32, 255)
    }

    model_param_saved_path = os.path.join(constants.TRAINED_MODEL_PARAM_DIR, "catboost_best_params.json")
    best_model, _ = select_best_model(
        model_name="CatBoost",
        pipe=pipe,
        hparams=hparams_random,
        X_train=X_train_features,
        y_train=y_train,
        cv=3,
        n_calls=30,
        n_initial_points=10,
        random_state=42,
        n_jobs=SEARCH_N_JOBS,
        model_param_saved_path=model_param_saved_path,
        mode="Random",
        verbose=VERBOSE
    )
    best_model = cast(Pipeline, best_model)
    _save_model_and_submission(
        best_model=best_model,
        model_tag="CatBoost",
        submission_base_path=constants.SUBMISSION_CATBOOST_PATH,
        model_base_path=constants.BEST_CATBOOST_MODEL_PATH
    )
    print("-"*32)


if __name__ == "__main__":
    _configure_quiet_runtime()
    X_train_features, y_train, X_test, X_test_features = get_features()
    train_svm()
    train_rf()
    train_xgb()
    train_lgbm()
    train_catboost()