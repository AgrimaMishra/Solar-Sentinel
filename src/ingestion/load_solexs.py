from astropy.io import fits
import pandas as pd
import numpy as np


def load_solexs(file_path):
    """
    Load a SoLEXS Light Curve FITS file.

    Parameters
    ----------
    file_path : str
        Path to .lc file

    Returns
    -------
    pd.DataFrame
        Clean dataframe with:
        Timestamp
        Soft_Xray_Counts
    """

    # Open FITS file
    hdul = fits.open(file_path)

    # RATE table
    rate_data = hdul[1].data

    # Convert to DataFrame
    df = pd.DataFrame(rate_data)

    # Fix FITS datatype issue
    df["TIME"] = df["TIME"].astype(np.float64)
    df["COUNTS"] = df["COUNTS"].astype(np.float64)

    # Convert timestamp
    df["Timestamp"] = pd.to_datetime(
        df["TIME"],
        unit="s",
        utc=True
    )

    # Rename column
    df.rename(
        columns={
            "COUNTS": "Soft_Xray_Counts"
        },
        inplace=True
    )

    # Keep only useful columns
    df = df[
        [
            "Timestamp",
            "Soft_Xray_Counts"
        ]
    ]

    # Handle missing values
    df["Soft_Xray_Counts"] = (
        df["Soft_Xray_Counts"]
        .interpolate()
        .bfill()
        .ffill()
    )

    hdul.close()

    return df