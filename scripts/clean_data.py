
import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

RAW_DIR = BASE_DIR / "data" / "raw"
CLEAN_DIR = BASE_DIR / "data" / "cleaned"

CLEAN_DIR.mkdir(parents=True, exist_ok=True)

orders = pd.read_csv(RAW_DIR / "olist_orders_dataset.csv")
items = pd.read_csv(RAW_DIR / "olist_order_items_dataset.csv")

def clean_orders(df):

    print("\nCleaning Orders Dataset...")

    # Remove exact duplicate records
    df = df.drop_duplicates()

    # Remove records without primary order ID
    df = df.dropna(subset=["order_id"])

    # Remove duplicate order IDs
    df = df.drop_duplicates(subset=["order_id"])

    # Normalize text formats
    df["order_status"] = (
        df["order_status"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    # Convert date columns into datetime format
    date_columns = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]

    for col in date_columns:
        df[col] = pd.to_datetime(df[col], errors="coerce")

    # Keep unavailable delivery dates as missing.
    # These may represent cancelled or undelivered orders.

    return df


def clean_items(df):

    print("\nCleaning Order Items Dataset...")

    # Remove exact duplicates
    df = df.drop_duplicates()

    # Remove records without order ID
    df = df.dropna(subset=["order_id"])

    # Remove duplicate order-item combinations
    df = df.drop_duplicates(
        subset=["order_id", "order_item_id"]
    )

    # Convert numerical columns
    for col in ["price", "freight_value"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

        # Negative prices and freight charges are invalid
        df.loc[df[col] < 0, col] = np.nan

    # Convert shipping limit date
    df["shipping_limit_date"] = pd.to_datetime(
        df["shipping_limit_date"],
        errors="coerce"
    )

    return df


# Store original counts
print("Original Orders:", len(orders))
print("Original Items:", len(items))

# Clean datasets
cleaned_orders = clean_orders(orders)
cleaned_items = clean_items(items)

# Save cleaned datasets
cleaned_orders.to_csv(
    CLEAN_DIR / "cleaned_orders.csv", index=False
)

cleaned_items.to_csv(
    CLEAN_DIR / "cleaned_order_items.csv", index=False
)

print("\n========== CLEANING RESULTS ==========")

print("Orders before:", len(orders))
print("Orders after:", len(cleaned_orders))

print("Items before:", len(items))
print("Items after:", len(cleaned_items))

print("\nMissing values in cleaned orders:")
print(cleaned_orders.isnull().sum())

print("\nMissing values in cleaned items:")
print(cleaned_items.isnull().sum())

print("\nCleaned datasets saved successfully!")
