import pandas as pd
from pathlib import Path

processed_folder = Path("data/processed")

all_files = sorted(
    processed_folder.glob("merged_*.csv")
)

dfs = []

for file in all_files:

    print(f"Loading {file.name}")

    df = pd.read_csv(
        file,
        parse_dates=["Timestamp"]
    )

    dfs.append(df)

master_df = pd.concat(
    dfs,
    ignore_index=True
)

print(master_df.shape)

master_df.to_csv(
    "data/processed/master_dataset.csv",
    index=False
)

print("Master dataset saved.")