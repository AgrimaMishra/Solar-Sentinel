from pathlib import Path
from astropy.io import fits
import pandas as pd

hel1os_root = Path("data/raw/hel1os")

records = []

for fits_file in hel1os_root.rglob("lightcurve_cdte1.fits"):

    try:
        hdul = fits.open(fits_file)

        data = hdul[5].data  # total band 1.8–90 keV

        start_time = data["ISOT"][0]
        end_time = data["ISOT"][-1]

        records.append({
            "file_path": str(fits_file),
            "start_time": start_time,
            "end_time": end_time
        })

        hdul.close()

    except Exception as e:
        print(f"Error: {fits_file}")
        print(e)

metadata_df = pd.DataFrame(records)

metadata_df.to_csv(
    "data/processed/hel1os_metadata.csv",
    index=False
)

print(metadata_df)