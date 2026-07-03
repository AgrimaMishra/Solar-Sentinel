import pandas as pd
from astropy.io import fits


def load_single_hel1os(file_path):

    hdul = fits.open(file_path)

    data = hdul[5].data

    df = pd.DataFrame(data)

    df["Timestamp"] = pd.to_datetime(
    df["ISOT"],
    utc=True)

    df = df[["Timestamp", "CTR"]]

    df.rename(
        columns={
            "CTR": "Hard_Xray_Count_Rate"
        },
        inplace=True
    )

    return df


def load_hel1os(file_paths):

    dfs = []

    for file in file_paths:
        dfs.append(load_single_hel1os(file))

    full_day_df = pd.concat(dfs)

    full_day_df = full_day_df.sort_values("Timestamp")

    full_day_df.reset_index(drop=True, inplace=True)

    return full_day_df