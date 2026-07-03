import pandas as pd

# ==========================
# LOAD FEATURES DATA
# ==========================

df = pd.read_csv(
    "data/features/master_features.csv",
    parse_dates=["Timestamp"]
)

# ==========================
# TIME-BASED SPLIT
# ==========================

split_idx = int(len(df) * 0.8)

train_df = df.iloc[:split_idx]

test_df = df.iloc[split_idx:]

# ==========================
# CREATE FEATURES/TARGET
# ==========================

X_train = train_df.drop(
    columns=[
        "Timestamp",
        "Current_Flare",
        "Future_Flare_5min"
    ]
)

y_train = train_df["Future_Flare_5min"]

X_test = test_df.drop(
    columns=[
        "Timestamp",
        "Current_Flare",
        "Future_Flare_5min"
    ]
)

y_test = test_df["Future_Flare_5min"]

# ==========================
# CHECK SPLIT
# ==========================

print("Train Start:")
print(train_df["Timestamp"].min())

print("\nTrain End:")
print(train_df["Timestamp"].max())

print("\nTest Start:")
print(test_df["Timestamp"].min())

print("\nTest End:")
print(test_df["Timestamp"].max())

print("\nTraining Shape:")
print(X_train.shape)

print("\nTesting Shape:")
print(X_test.shape)

# ==========================
# SAVE SPLITS
# ==========================

X_train.to_csv(
    "data/splits/X_train.csv",
    index=False
)

X_test.to_csv(
    "data/splits/X_test.csv",
    index=False
)

y_train.to_csv(
    "data/splits/y_train.csv",
    index=False
)

y_test.to_csv(
    "data/splits/y_test.csv",
    index=False
)

print("\nTrain/Test files saved.")
