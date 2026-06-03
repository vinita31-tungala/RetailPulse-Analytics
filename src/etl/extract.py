import pandas as pd
import os


def extract_data():

    print("Reading CSV files...")

    files = {
        "customers": "data/processed/customers_table.csv",
        "orders": "data/processed/orders_table.csv",
        "order_items": "data/processed/order_items_table.csv",
        "payments": "data/processed/payments_table.csv",
        "products": "data/processed/products_table.csv"
    }

    data = {}

    for name, path in files.items():

        # Check file exists
        if not os.path.exists(path):
            raise FileNotFoundError(
                f"{path} not found."
            )

        # Read CSV
        df = pd.read_csv(path)

        # Check empty
        if df.empty:
            raise ValueError(
                f"{name} dataset is empty."
            )

        print(f"{name} loaded successfully.")
        print(f"Shape: {df.shape}")

        data[name] = df

    return data