from myUtils import *
from pathlib import Path
import numpy as np

def preextract_features():    
    fe = extract_features(n_jobs=-1)
    train_path = Path(TRAIN_FEATURES_CACHE_PATH)
    X_train_path = Path(TRAIN_DATA_PATH)
    X_train_dir = TRAIN_IMAGE_DIR
    X_train, _ = load_data(X_train_path, X_train_dir)
    X_train_features = fe.fit_transform(X_train)
    np.savez_compressed(train_path, features=X_train_features)
    print(f"Pre-extracted features for training data saved to {train_path}")
    test_path = Path(TEST_FEATURES_CACHE_PATH)
    X_test_path = Path(TEST_DATA_PATH)
    X_test_dir = TEST_IMAGE_DIR
    X_test, _ = load_data(X_test_path, X_test_dir)
    X_test_features = fe.transform(X_test)
    np.savez_compressed(test_path, features=X_test_features)
    print(f"Pre-extracted features for test data saved to {test_path}")
    return

if __name__ == "__main__":
    preextract_features()