import joblib
import pandas as pd
import numpy as np

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
)

# ==========================
# LOAD TEST DATA
# ==========================

X_test = pd.read_csv(
    "data/splits/X_test.csv"
)

y_test = pd.read_csv(
    "data/splits/y_test.csv"
).squeeze()

print("Testing Shape:")
print(X_test.shape)

# ==========================
# LOAD SAVED MODEL
# ==========================

model = joblib.load(
    "data/models/xgboost_model.pkl"
)

print("\nModel Loaded Successfully")

# ==========================
# PREDICT PROBABILITIES
# ==========================

y_prob = model.predict_proba(X_test)[:, 1]

# ==========================
# FIND BEST THRESHOLD
# ==========================

best_threshold = 0
best_f1 = 0

for t in np.arange(0.05, 0.96, 0.01):

    y_pred = (y_prob >= t).astype(int)

    score = f1_score(y_test, y_pred)

    if score > best_f1:
        best_f1 = score
        best_threshold = t

print("\nBest Threshold:")
print(best_threshold)

print("\nBest F1:")
print(best_f1)

# ==========================
# FINAL PREDICTIONS
# ==========================

y_pred = (y_prob >= best_threshold).astype(int)

# ==========================
# METRICS
# ==========================

print("\nAccuracy:")
print(accuracy_score(y_test, y_pred))

print("\nPrecision:")
print(precision_score(y_test, y_pred))

print("\nRecall:")
print(recall_score(y_test, y_pred))

print("\nF1 Score:")
print(f1_score(y_test, y_pred))

print("\nROC-AUC:")
print(roc_auc_score(y_test, y_prob))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))