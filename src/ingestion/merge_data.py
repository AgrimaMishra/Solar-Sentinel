import pandas as pd

def merge_streams(solexs_df, hel1os_df):

    solexs_df = solexs_df.copy()
    hel1os_df = hel1os_df.copy()

    solexs_df["Timestamp"] = (
        solexs_df["Timestamp"]
        .astype("datetime64[us, UTC]")
    )

    hel1os_df["Timestamp"] = (
        hel1os_df["Timestamp"]
        .astype("datetime64[us, UTC]")
    )

    print("\nINSIDE MERGE:")
    print(solexs_df["Timestamp"].dtype)
    print(hel1os_df["Timestamp"].dtype)

    merged_df = pd.merge_asof(
        solexs_df.sort_values("Timestamp"),
        hel1os_df.sort_values("Timestamp"),
        on="Timestamp",
        direction="nearest"
    )

    return merged_df