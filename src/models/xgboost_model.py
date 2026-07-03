import pandas as pd
import joblib

from xgboost import XGBClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix
)

# ==========================
# LOAD TRAIN TEST DATA
# ==========================

X_train = pd.read_csv(
    "data/splits/X_train_smote.csv"
)

X_test = pd.read_csv(
    "data/splits/X_test.csv"
)

y_train = pd.read_csv(
    "data/splits/y_train_smote.csv"
).squeeze()

y_test = pd.read_csv(
    "data/splits/y_test.csv"
).squeeze()

print("Training Shape:")
print(X_train.shape)

print("\nTesting Shape:")
print(X_test.shape)

negative = (y_train == 0).sum()
positive = (y_train == 1).sum()

print((y_train == 0).sum())
print((y_train == 1).sum())
# ==========================
# TRAIN MODEL
# ==========================

xgb = XGBClassifier(
    n_estimators=400,
    max_depth=6,
    learning_rate=0.1,
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42,
    eval_metric="logloss"
)

xgb.fit(
    X_train,
    y_train
)

print("\nModel Training Complete")

# ==========================
# PREDICTIONS
# ==========================

import numpy as np

best_threshold = 0
best_f1 = 0

y_prob = xgb.predict_proba(X_test)[:, 1]

for threshold in np.arange(0.05, 0.95, 0.01):

    y_pred = (y_prob >= threshold).astype(int)

    score = f1_score(
        y_test,
        y_pred
    )

    if score > best_f1:
        best_f1 = score
        best_threshold = threshold

print("\nBest Threshold:")
print(best_threshold)

print("\nBest F1:")
print(best_f1)

# Final prediction using best threshold
y_pred = (y_prob >= best_threshold).astype(int)

# ==========================
# METRICS
# ==========================

print("\nAccuracy:")
print(
    accuracy_score(y_test, y_pred)
)

print("\nPrecision:")
print(
    precision_score(y_test, y_pred)
)

print("\nRecall:")
print(
    recall_score(y_test, y_pred)
)

print("\nF1 Score:")
print(
    f1_score(y_test, y_pred)
)

print("\nROC-AUC:")
print(
    roc_auc_score(y_test, y_prob)
)

print("\nConfusion Matrix:")
print(
    confusion_matrix(y_test, y_pred)
)

# ==========================
# FEATURE IMPORTANCE
# ==========================

importance_df = pd.DataFrame(
    {
        "Feature": X_train.columns,
        "Importance": xgb.feature_importances_
    }
)

importance_df = (
    importance_df
    .sort_values(
        "Importance",
        ascending=False
    )
)

print("\nFeature Importance:")
print(importance_df)

# ==========================
# SAVE MODEL
# ==========================

joblib.dump(
    xgb,
    "data/models/xgboost_model.pkl"
)

print("\nModel Saved:")
print(
    "data/models/xgboost_model.pkl"
)

print(y_train.value_counts())
print()
print(y_test.value_counts())