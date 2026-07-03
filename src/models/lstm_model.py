import pandas as pd
import numpy as np
import joblib

from sklearn.preprocessing import StandardScaler

from tensorflow.keras import Sequential
from tensorflow.keras.layers import (
    Input,
    LSTM,
    Dense,
    Dropout
)
from tensorflow.keras.callbacks import EarlyStopping

# ==========================
# LOAD DATA
# ==========================

X_train = pd.read_csv(
    "data/splits/X_train.csv"
)

X_test = pd.read_csv(
    "data/splits/X_test.csv"
)

y_train = pd.read_csv(
    "data/splits/y_train.csv"
).squeeze()

y_test = pd.read_csv(
    "data/splits/y_test.csv"
).squeeze()

print("Training Shape:")
print(X_train.shape)

print("\nTesting Shape:")
print(X_test.shape)

# ==========================
# FEATURE SCALING
# ==========================

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

joblib.dump(
    scaler,
    "data/models/lstm_scaler.pkl"
)

print("\nScaling Complete")

# ==========================
# CREATE SEQUENCES
# ==========================

WINDOW = 60

def create_sequences(X, y, window):

    X_seq = []
    y_seq = []

    for i in range(window, len(X)):

        X_seq.append(
            X[i-window:i]
        )

        y_seq.append(
            y.iloc[i]
        )

    return (
        np.array(X_seq),
        np.array(y_seq)
    )


X_train_seq, y_train_seq = create_sequences(
    X_train,
    y_train,
    WINDOW
)

X_test_seq, y_test_seq = create_sequences(
    X_test,
    y_test,
    WINDOW
)

print("\nSequence Shapes")

print(X_train_seq.shape)
print(y_train_seq.shape)

print(X_test_seq.shape)
print(y_test_seq.shape)

# ==========================
# TRAIN / VALIDATION SPLIT
# ==========================

split = int(len(X_train_seq) * 0.8)

X_train_final = X_train_seq[:split]
y_train_final = y_train_seq[:split]

X_val = X_train_seq[split:]
y_val = y_train_seq[split:]

print("\nFinal Training Shape:")
print(X_train_final.shape)

print("\nValidation Shape:")
print(X_val.shape)

# ==========================
# BUILD MODEL
# ==========================

model = Sequential([

    Input(shape=(WINDOW, X_train_seq.shape[2])),

    LSTM(64),

    Dropout(0.3),

    Dense(
        32,
        activation="relu"
    ),

    Dropout(0.3),

    Dense(
        1,
        activation="sigmoid"
    )

])

model.compile(

    optimizer="adam",

    loss="binary_crossentropy",

    metrics=["accuracy"]

)

model.summary()

# ==========================
# CLASS WEIGHTS
# ==========================

negative = (y_train_final == 0).sum()
positive = (y_train_final == 1).sum()

class_weight = {

    0: 1.0,

    1: float(negative / positive)

}

print("\nClass Weight:")
print(class_weight)

# ==========================
# TRAIN MODEL
# ==========================

early_stop = EarlyStopping(

    monitor="val_loss",

    patience=3,

    restore_best_weights=True

)

history = model.fit(

    X_train_final,

    y_train_final,

    validation_data=(

        X_val,

        y_val

    ),

    epochs=20,

    batch_size=256,

    callbacks=[early_stop],

    class_weight=class_weight,

    verbose=1

)

# ==========================
# SAVE MODEL
# ==========================

model.save(
    "data/models/lstm_model.keras"
)

joblib.dump(
    scaler,
    "data/models/lstm_scaler.pkl"
)

# ==========================
# SAVE VALIDATION SET
# ==========================

np.save(
    "data/splits/X_val_seq.npy",
    X_val
)

np.save(
    "data/splits/y_val_seq.npy",
    y_val
)

print("\nValidation Set Saved")

print("\nModel Saved")