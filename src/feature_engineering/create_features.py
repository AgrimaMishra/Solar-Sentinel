import pandas as pd
import numpy as np

# ==========================
# LOAD LABELED DATA
# ==========================

df = pd.read_csv(
    "data/labels/master_labeled.csv",
    parse_dates=["Timestamp"]
)

# ==========================
# MOVING AVERAGES
# ==========================

df["Soft_MA_60"] = (
    df["Soft_Xray_Counts"]
    .rolling(60)
    .mean()
)

df["Hard_MA_60"] = (
    df["Hard_Xray_Count_Rate"]
    .rolling(60)
    .mean()
)

# ==========================
# ROLLING STANDARD DEVIATION
# ==========================

df["Soft_STD_60"] = (
    df["Soft_Xray_Counts"]
    .rolling(60)
    .std()
)

df["Hard_STD_60"] = (
    df["Hard_Xray_Count_Rate"]
    .rolling(60)
    .std()
)

# ==========================
# ROLLING MAXIMUM
# ==========================

df["Soft_Max_60"] = (
    df["Soft_Xray_Counts"]
    .rolling(60)
    .max()
)

df["Hard_Max_60"] = (
    df["Hard_Xray_Count_Rate"]
    .rolling(60)
    .max()
)

# ==========================
# ROLLING MINIMUM
# ==========================

df["Soft_Min_60"] = (
    df["Soft_Xray_Counts"]
    .rolling(60)
    .min()
)

df["Hard_Min_60"] = (
    df["Hard_Xray_Count_Rate"]
    .rolling(60)
    .min()
)

# ==========================
# DIFFERENCES
# ==========================

df["Soft_Diff"] = (
    df["Soft_Xray_Counts"]
    .diff()
)

df["Hard_Diff"] = (
    df["Hard_Xray_Count_Rate"]
    .diff()
)


# ==========================
# LAG FEATURES
# ==========================

df["Soft_Lag_60"] = (
    df["Soft_Xray_Counts"]
    .shift(60)
)

df["Hard_Lag_60"] = (
    df["Hard_Xray_Count_Rate"]
    .shift(60)
)

# ==========================
# EXPONENTIAL MOVING AVERAGES
# ==========================

df["Soft_EMA_30"] = (
    df["Soft_Xray_Counts"]
    .ewm(span=30, adjust=False)
    .mean()
)

df["Soft_EMA_60"] = (
    df["Soft_Xray_Counts"]
    .ewm(span=60, adjust=False)
    .mean()
)

df["Hard_EMA_30"] = (
    df["Hard_Xray_Count_Rate"]
    .ewm(span=30, adjust=False)
    .mean()
)

df["Hard_EMA_60"] = (
    df["Hard_Xray_Count_Rate"]
    .ewm(span=60, adjust=False)
    .mean()
)

# ==========================
# SLOPE FEATURES
# ==========================

df["Soft_Slope_60"] = (
    df["Soft_Xray_Counts"] -
    df["Soft_Lag_60"]
) / 60

df["Hard_Slope_60"] = (
    df["Hard_Xray_Count_Rate"] -
    df["Hard_Lag_60"]
) / 60

# ==========================
# ACCELERATION
# ==========================

df["Soft_Acceleration"] = (
    df["Soft_Diff"]
    .diff()
)

df["Hard_Acceleration"] = (
    df["Hard_Diff"]
    .diff()
)

# ==========================
# COEFFICIENT OF VARIATION
# ==========================

df["Soft_CV"] = (
    df["Soft_STD_60"] /
    (df["Soft_MA_60"] + 1e-6)
)

df["Hard_CV"] = (
    df["Hard_STD_60"] /
    (df["Hard_MA_60"] + 1e-6)
)

# ==========================
# Z SCORE
# ==========================

df["Soft_ZScore"] = (
    (
        df["Soft_Xray_Counts"] -
        df["Soft_MA_60"]
    )
    /
    (df["Soft_STD_60"] + 1e-6)
)

df["Hard_ZScore"] = (
    (
        df["Hard_Xray_Count_Rate"] -
        df["Hard_MA_60"]
    )
    /
    (df["Hard_STD_60"] + 1e-6)
)

# ==========================
# FLUX RATIO
# ==========================

df["Flux_Ratio"] = (
    df["Soft_Xray_Counts"] /
    (df["Hard_Xray_Count_Rate"] + 1)
)

# ==========================
# CLEANUP
# ==========================

df.replace(
    [np.inf, -np.inf],
    np.nan,
    inplace=True
)
print(df.isna().sum())
df.dropna(inplace=True)

# ==========================
# SAVE
# ==========================

df.to_csv(
    "data/features/master_features.csv",
    index=False
)

# ==========================
# CHECK
# ==========================

print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nTarget Distribution:")
print(df["Future_Flare_5min"].value_counts())