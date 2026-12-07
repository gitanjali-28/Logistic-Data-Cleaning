
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

orders_path = BASE_DIR / "data" / "raw" / "olist_orders_dataset.csv"
items_path = BASE_DIR / "data" / "raw" / "olist_order_items_dataset.csv"

orders = pd.read_csv(orders_path)
items = pd.read_csv(items_path)

def explore_data(df, name):

    print("\n" + "=" * 50)
    print(f"DATA EXPLORATION: {name}")
    print("=" * 50)

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nDataset shape:")
    print(df.shape)

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate records:")
    print(df.duplicated().sum())

    print("\nStatistical summary:")
    print(df.describe(include="all").T)

    print("\nUnique values:")
    for column in df.select_dtypes(include="object").columns:
        print(column, ":", df[column].nunique())

explore_data(orders, "Orders Dataset")
explore_data(items, "Order Items Dataset")

print("\nData exploration completed!")
