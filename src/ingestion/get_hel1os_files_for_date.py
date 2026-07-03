import pandas as pd


def get_hel1os_files_for_date(date):

    metadata = pd.read_csv(
        "data/processed/hel1os_metadata.csv"
    )

    metadata["start_time"] = pd.to_datetime(
        metadata["start_time"]
    )

    metadata["end_time"] = pd.to_datetime(
        metadata["end_time"]
    )

    day_start = pd.Timestamp(f"{date[:4]}-{date[4:6]}-{date[6:8]}")

    day_end = day_start + pd.Timedelta(days=1)

    selected = metadata[
        (metadata["start_time"] < day_end)
        &
        (metadata["end_time"] >= day_start)
    ]

    selected = selected.sort_values("start_time")

    return selected["file_path"].tolist()

print(get_hel1os_files_for_date("20260503"))