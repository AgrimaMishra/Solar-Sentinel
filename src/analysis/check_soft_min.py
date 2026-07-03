import pandas as pd

df = pd.read_csv(
    "data/features/master_features.csv"
)

print(
    df.groupby("Future_Flare_5min")["Soft_Min_60"]
    .describe()
)

import matplotlib.pyplot as plt

flare = df[
    df["Future_Flare_5min"] == 1
]["Soft_Min_60"]

non_flare = df[
    df["Future_Flare_5min"] == 0
]["Soft_Min_60"]

plt.hist(
    non_flare,
    bins=50,
    alpha=0.5,
    label="No Flare"
)

plt.hist(
    flare,
    bins=50,
    alpha=0.5,
    label="Future Flare"
)

plt.legend()
plt.show()

import pandas as pd

df = pd.read_csv(
    "data/features/master_features.csv"
)

overlap = (
    (df["Current_Flare"] == 1)
    &
    (df["Future_Flare_5min"] == 1)
)

print("Overlap rows:")
print(overlap.sum())

print("Current flare rows:")
print(df["Current_Flare"].sum())

print(
    "\nOverlap percentage:"
)

print(
    100 *
    overlap.sum()
    /
    df["Current_Flare"].sum()
)