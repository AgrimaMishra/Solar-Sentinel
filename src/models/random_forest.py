import pandas as pd
import joblib
from pathlib import Path

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
)

# ==========================
# Load data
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

# ==========================
# Train model
# ==========================

rf = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

rf.fit(
    X_train,
    y_train
)

print("\nModel Training Complete")

# ==========================
# Predictions
# ==========================

y_pred = rf.predict(X_test)

y_prob = rf.predict_proba(X_test)[:, 1]

# ==========================
# Metrics
# ==========================

accuracy = accuracy_score(
    y_test,
    y_pred
)

precision = precision_score(
    y_test,
    y_pred
)

recall = recall_score(
    y_test,
    y_pred
)

f1 = f1_score(
    y_test,
    y_pred
)

roc_auc = roc_auc_score(
    y_test,
    y_prob
)

cm = confusion_matrix(
    y_test,
    y_pred
)

print("\nAccuracy:")
print(accuracy)

print("\nPrecision:")
print(precision)

print("\nRecall:")
print(recall)

print("\nF1 Score:")
print(f1)

print("\nROC-AUC:")
print(roc_auc)

print("\nConfusion Matrix:")
print(cm)
print(X_train.columns.tolist())
print(X_train.head())

feature_importance = pd.DataFrame(
    {
        "Feature": X_train.columns,
        "Importance": rf.feature_importances_
    }
)

feature_importance = (
    feature_importance
    .sort_values(
        by="Importance",
        ascending=False
    )
)

print(feature_importance)

# ==========================
# SAVE MODEL
# ==========================

Path("data/models").mkdir(
    exist_ok=True
)

joblib.dump(
    rf,
    "data/models/random_forest_model.pkl"
)

print("\nModel Saved:")
print("data/models/random_forest_model.pkl")