import pandas as pd

df = pd.read_csv(
    "data/processed/master_dataset.csv",
    parse_dates=["Timestamp"]
)

threshold = (
    df["Soft_Xray_Counts"].mean()
    + 3 * df["Soft_Xray_Counts"].std()
)

print("Threshold:")
print(threshold)

df["Current_Flare"] = (
    df["Soft_Xray_Counts"] > threshold
).astype(int)

print("\nFlare Rows:")
print(df["Current_Flare"].sum())

print("\nFlare Percentage:")
print(
    100 * df["Current_Flare"].mean()
)

LOOKAHEAD = 300

future_flare = []

flare_array = df["Current_Flare"].values

for i in range(len(df)):

    if flare_array[i] == 1:
        future_flare.append(0)
        continue

    end_idx = min(
        i + LOOKAHEAD + 1,
        len(df)
    )

    future_window = flare_array[i + 1:end_idx]

    label = (
        future_window.max()
        if len(future_window) > 0
        else 0
    )

    future_flare.append(label)

df["Future_Flare_5min"] = future_flare

print("\nFuture Flare Rows:")
print(df["Future_Flare_5min"].sum())

print("\nFuture Flare Percentage:")
print(
    100 * df["Future_Flare_5min"].mean()
)

print(df.columns)

df.to_csv(
    "data/labels/master_labeled.csv",
    index=False
)

print("\nLabeled dataset saved.")

overlap = (
    (df["Current_Flare"] == 1) &
    (df["Future_Flare_5min"] == 1)
).sum()

print(overlap)