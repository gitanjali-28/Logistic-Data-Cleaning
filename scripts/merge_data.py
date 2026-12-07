
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

CLEAN_DIR = BASE_DIR / "data" / "cleaned"

orders_path = CLEAN_DIR / "cleaned_orders.csv"
items_path = CLEAN_DIR / "cleaned_order_items.csv"

orders = pd.read_csv(
    orders_path,
    parse_dates=[
        "order_purchase_timestamp",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]
)

items = pd.read_csv(items_path)

# Merge datasets using order_id
merged = pd.merge(
    orders,
    items,
    on="order_id",
    how="inner",
    validate="one_to_many"
)

# Calculate actual delivery time in days
merged["delivery_days"] = (
    merged["order_delivered_customer_date"]
    - merged["order_purchase_timestamp"]
).dt.total_seconds() / 86400

# Calculate delivery delay
merged["delivery_delay_days"] = (
    merged["order_delivered_customer_date"]
    - merged["order_estimated_delivery_date"]
).dt.total_seconds() / 86400

# Save merged dataset
output_path = CLEAN_DIR / "cleaned_logistics_data.csv"

merged.to_csv(output_path, index=False)

print("\n========== MERGE RESULTS ==========")
print("Merged dataset shape:", merged.shape)

print("\nFirst 5 records:")
print(merged.head())

print("\nDelivery information:")
print(merged[
    ["order_status", "delivery_days", "delivery_delay_days"]
].head())

print("\nMerged logistics dataset saved successfully!")
