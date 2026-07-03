from pathlib import Path
from process_day import process_day

solexs_root = Path("data/raw/solexs")

dates = []

for folder in sorted(solexs_root.iterdir()):

    if folder.is_dir():

        date = folder.name.split("_")[3]

        dates.append(date)

print(dates)

for date in dates:

    process_day(date)

print("\nAll days processed.")