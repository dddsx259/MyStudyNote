from myUtils import *
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

X_train_features, y_train, X_test, X_test_features = get_features()

def train_lr(Xs, y):
    lr = LogisticRegression(max_iter=10000)
    
    X_tr, X_val, y_tr, y_val = train_test_split(Xs, y, test_size=0.1, random_state=42)
    lr.fit(X_tr, y_tr)
    val_score = lr.score(X_val, y_val)
    print(f"Validation Accuracy: {val_score:.4f}")
    return lr


train_lr(X_train_features, y_train)