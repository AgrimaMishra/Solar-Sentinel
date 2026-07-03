import pandas as pd

# Load one day
df = pd.read_csv(
    "data/processed/merged_20260501.csv",
    parse_dates=["Timestamp"]
)

print("\nFIRST 5 ROWS")
print(df.head())

print("\nDATASET SHAPE")
print(df.shape)

print("\nCOLUMN NAMES")
print(df.columns)

print("\nDATA TYPES")
print(df.dtypes)

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nSUMMARY STATISTICS")
print(df.describe())

print("\nNEGATIVE SOFT VALUES")
print((df["Soft_Xray_Counts"] < 0).sum())

print("\nNEGATIVE HARD VALUES")
print((df["Hard_Xray_Count_Rate"] < 0).sum())

print("\nDUPLICATE TIMESTAMPS")
print(df["Timestamp"].duplicated().sum())

print("\nSTART TIME")
print(df["Timestamp"].min())

print("\nEND TIME")
print(df["Timestamp"].max())