import joblib
import json
from pathlib import Path
import logging
from . import logger_setter
from datetime import datetime
from . import constants

def load_model(path, mode='model', pipe=None):
    logger_setter.set_logger(log_dir=constants.LOG_DIR, 
                             log_name=f"model_loader/{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}",
                             log_level=logging.INFO)
    path = Path(path)
    if not path.exists():
        logging.error(f"File not found: {path}")
        raise FileNotFoundError(f"File not found: {path}")
    
    if mode == 'model':
        logging.info(f"Loading best model from {path}...")
        model = joblib.load(path)
        logging.info(f"Successfully loaded best model from {path}.")
        return model
    elif mode == 'params':
        logging.info(f"Loading best model parameters from {path}...")
        with open(path, 'r') as f:
            params = json.load(f)
        logging.info(f"Successfully loaded best model parameters from {path}.")
        if pipe is None:
            logging.warning("No pipeline provided. Returning parameters only.")
            return params
        else:
            valid_params = {k: v for k, v in params.items() if k in pipe.get_params()}
            invalid_keys = set(params.keys()) - set(valid_params.keys())
            if invalid_keys:
                logging.warning(f"Ignoring invalid parameters: {invalid_keys}")
            pipe.set_params(**valid_params)
            return pipe
    else:
        logging.error(f"Invalid mode: {mode}. Use 'model' or 'params'.")
        raise ValueError("Invalid mode. Use 'model' or 'params'.")