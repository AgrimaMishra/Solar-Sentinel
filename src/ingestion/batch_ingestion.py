from pathlib import Path

solexs_root = Path("data/raw/solexs")

dates = []

for folder in sorted(solexs_root.iterdir()):

    if folder.is_dir():

        date = folder.name.split("_")[3]

        dates.append(date)

print(dates)


def find_solexs_file(date):

    solexs_folder = Path(
        f"data/raw/solexs/AL1_SLX_L1_{date}_v1.0"
    )

    lc_files = list(
    solexs_folder.rglob("*.lc.gz")
)

    return lc_files[0]

from pathlib import Path


def find_hel1os_files(date):

    hel1os_root = Path("data/raw/hel1os")

    fits_files = []

    for folder in hel1os_root.iterdir():

        if folder.is_dir() and date in folder.name:

            target = folder / "cdte" / "lightcurve_cdte1.fits"

            if target.exists():

                fits_files.append(str(target))

    return sorted(fits_files)
print(find_solexs_file("20260501"))