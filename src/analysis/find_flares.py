import pandas as pd

df = pd.read_csv(
    "data/processed/merged_20260501.csv"
)

soft_threshold = 100

flares = df[
    df["Soft_Xray_Counts"] > soft_threshold
]

print(flares.head())

print("\nTOTAL FLARE SECONDS")
print(len(flares))

flares = df[df["Soft_Xray_Counts"] > 100]

print("\nFIRST FLARE TIME")
print(flares["Timestamp"].min())

print("\nLAST FLARE TIME")
print(flares["Timestamp"].max())

mean_soft = df["Soft_Xray_Counts"].mean()

std_soft = df["Soft_Xray_Counts"].std()

flare_threshold = mean_soft + 3 * std_soft

print(flare_threshold)

flare_df = df[
    df["Soft_Xray_Counts"] > flare_threshold
]

print(flare_df.head())

print("\nTotal flare seconds:")
print(len(flare_df))