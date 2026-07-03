import pandas as pd

from imblearn.over_sampling import SMOTE

# ==========================
# LOAD TRAIN DATA
# ==========================

X_train = pd.read_csv(
    "data/splits/X_train.csv"
)

y_train = pd.read_csv(
    "data/splits/y_train.csv"
).squeeze()

print("Before SMOTE")

print(y_train.value_counts())

# ==========================
# APPLY SMOTE
# ==========================

smote = SMOTE(
    sampling_strategy=0.1,
    random_state=42
)

X_resampled, y_resampled = smote.fit_resample(
    X_train,
    y_train
)

print("\nAfter SMOTE")

print(
    pd.Series(y_resampled).value_counts()
)

# ==========================
# SAVE
# ==========================

X_resampled.to_csv(
    "data/splits/X_train_smote.csv",
    index=False
)

pd.Series(y_resampled).to_csv(
    "data/splits/y_train_smote.csv",
    index=False
)

print("\nSMOTE dataset saved.")