import numpy as np
import pandas as pd
import joblib

from tensorflow.keras.models import load_model

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix
)

# ==========================
# LOAD DATA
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
# LOAD SCALER
# ==========================

scaler = joblib.load(
    "data/models/lstm_scaler.pkl"
)

X_test = scaler.transform(X_test)

# ==========================
# CREATE TEST SEQUENCES
# ==========================

WINDOW = 60

def create_sequences(X, y):

    X_seq = []
    y_seq = []

    for i in range(WINDOW, len(X)):

        X_seq.append(
            X[i-WINDOW:i]
        )

        y_seq.append(
            y.iloc[i]
        )

    return (
        np.array(X_seq),
        np.array(y_seq)
    )

X_test_seq, y_test_seq = create_sequences(
    X_test,
    y_test
)

print("\nTest Sequence Shape:")
print(X_test_seq.shape)

# ==========================
# LOAD VALIDATION SET
# ==========================

X_val = np.load(
    "data/splits/X_val_seq.npy"
)

y_val = np.load(
    "data/splits/y_val_seq.npy"
)

print("\nValidation Shape:")
print(X_val.shape)

# ==========================
# LOAD MODEL
# ==========================

model = load_model(
    "data/models/lstm_model.keras"
)

print("\nModel Loaded Successfully")

# ==========================
# VALIDATION PREDICTIONS
# ==========================

val_prob = model.predict(
    X_val,
    verbose=0
).flatten()

# ==========================
# FIND BEST THRESHOLD
# ==========================

best_threshold = 0.5
best_f1 = 0

for t in np.arange(0.10, 0.99, 0.01):

    pred = (
        val_prob >= t
    ).astype(int)

    score = f1_score(
        y_val,
        pred
    )

    if score > best_f1:

        best_f1 = score
        best_threshold = t

print("\nBest Threshold (Validation):")
print(best_threshold)

print("\nValidation Best F1:")
print(best_f1)

# ==========================
# TEST PREDICTIONS
# ==========================

y_prob = model.predict(
    X_test_seq,
    verbose=0
).flatten()

y_pred = (
    y_prob >= best_threshold
).astype(int)

# ==========================
# FINAL TEST METRICS
# ==========================

print("\nAccuracy:")
print(
    accuracy_score(
        y_test_seq,
        y_pred
    )
)

print("\nPrecision:")
print(
    precision_score(
        y_test_seq,
        y_pred
    )
)

print("\nRecall:")
print(
    recall_score(
        y_test_seq,
        y_pred
    )
)

print("\nF1 Score:")
print(
    f1_score(
        y_test_seq,
        y_pred
    )
)

print("\nROC-AUC:")
print(
    roc_auc_score(
        y_test_seq,
        y_prob
    )
)

print("\nConfusion Matrix:")
print(
    confusion_matrix(
        y_test_seq,
        y_pred
    )
)