
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = (
    BASE_DIR / "data" / "cleaned" /
    "cleaned_logistics_data.csv"
)

OUTPUT_DIR = BASE_DIR / "data" / "cleaned"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

# Chart 1: Order status distribution
status_counts = df["order_status"].value_counts()

plt.figure(figsize=(9, 5))
status_counts.plot(kind="bar")
plt.title("Distribution of Order Status")
plt.xlabel("Order Status")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "order_status.png")
plt.show()

# Chart 2: Delivery time distribution
delivery_days = pd.to_numeric(
    df["delivery_days"], errors="coerce"
).dropna()

plt.figure(figsize=(9, 5))
plt.hist(delivery_days, bins=30)
plt.title("Distribution of Delivery Time")
plt.xlabel("Delivery Time (Days)")
plt.ylabel("Frequency")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "delivery_time.png")
plt.show()

print("\nCharts saved successfully!")
