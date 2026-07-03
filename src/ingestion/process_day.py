from load_solexs import load_solexs
from load_hel1os import load_hel1os
from merge_data import merge_streams

from batch_ingestion import find_solexs_file
from get_hel1os_files_for_date import get_hel1os_files_for_date

from pathlib import Path


def process_day(date):

    print(f"\nProcessing {date}...")

    # SoLEXS
    solexs_file = find_solexs_file(date)

    print("SOLEXS FILE FOUND:")
    print(solexs_file)
    print(type(solexs_file))

    solexs_df = load_solexs(solexs_file)

    # HEL1OS
    hel1os_files = get_hel1os_files_for_date(date)

    hel1os_df = load_hel1os(hel1os_files)

    print("\nSOLEXS Timestamp dtype:")
    print(solexs_df["Timestamp"].dtype)

    print("\nHEL1OS Timestamp dtype:")
    print(hel1os_df["Timestamp"].dtype)

    # Merge
    merged_df = merge_streams(
        solexs_df,
        hel1os_df
    )

    # Save
    output_path = (
        Path("data/processed")
        / f"merged_{date}.csv"
    )

    merged_df.to_csv(
        output_path,
        index=False
    )

    print(
        f"Saved: {output_path}"
    )

    print(
        f"Rows: {len(merged_df)}"
    )

    return merged_df
