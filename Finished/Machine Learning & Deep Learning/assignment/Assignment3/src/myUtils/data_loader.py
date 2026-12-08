import pandas as pd
import logging
from . import logger_setter
from . import constants
from datetime import datetime
import numpy as np

def load_data(file_path, image_path, has_label=True):
    logger_setter.set_logger(log_dir=constants.LOG_DIR, log_name=f"data_loader/{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}")
    data = pd.read_csv(file_path)
    X = data['im_name']
    X = X.apply(lambda x: f"{image_path}/{x}")
    y = data['label'] if has_label else None
    logging.debug(f"Successfully loaded data from {file_path}.")
    logging.debug(f"Number of samples: {len(X)}, first 5 samples: \n{X.head(5)}")
    return X, y

def get_features():
    _, y_train = load_data(constants.TRAIN_DATA_PATH, constants.TRAIN_IMAGE_DIR)
    X_test, _ = load_data(constants.TEST_DATA_PATH, constants.TEST_IMAGE_DIR, has_label=False)
    X_train_features = np.load(constants.TRAIN_FEATURES_CACHE_PATH)['features']
    X_test_features = np.load(constants.TEST_FEATURES_CACHE_PATH)['features']
    return X_train_features, y_train, X_test, X_test_features