import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "data/processed/merged_20260501.csv",
    parse_dates=["Timestamp"]
)

plt.figure(figsize=(15,5))

plt.plot(
    df["Timestamp"],
    df["Soft_Xray_Counts"],
    label="Soft X-Ray"
)

plt.plot(
    df["Timestamp"],
    df["Hard_Xray_Count_Rate"],
    label="Hard X-Ray"
)

plt.legend()

plt.xlabel("Time")
plt.ylabel("Counts")

plt.title("Solar Activity - 2026-05-01")

plt.tight_layout()

plt.show()