
import pandas as pd
from pathlib import Path

# Get project directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Dataset paths
orders_path = BASE_DIR / "data" / "raw" / "olist_orders_dataset.csv"
items_path = BASE_DIR / "data" / "raw" / "olist_order_items_dataset.csv"

# Check whether files exist
for path in [orders_path, items_path]:
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")

# Load datasets
orders = pd.read_csv(orders_path)
items = pd.read_csv(items_path)

print("\n========== ORDERS DATASET ==========")
print(orders.head())
print("\nShape:", orders.shape)
print("\nColumns:", orders.columns.tolist())

print("\n========== ORDER ITEMS DATASET ==========")
print(items.head())
print("\nShape:", items.shape)
print("\nColumns:", items.columns.tolist())

print("\nData loaded successfully!")
