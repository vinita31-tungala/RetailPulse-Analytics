import pandas as pd
from sqlalchemy import create_engine
import os


# -----------------------------
# DATABASE CONFIG
# -----------------------------
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "root123")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME", "retail_db")

DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"

engine = create_engine(DATABASE_URL)


# -----------------------------
# FILE PATHS
# -----------------------------
CUSTOMERS_PATH = "data/processed/customers.csv"
ORDERS_PATH = "data/processed/orders.csv"
ORDER_ITEMS_PATH = "data/processed/order_items.csv"
PAYMENTS_PATH = "data/processed/payments.csv"
PRODUCTS_PATH = "data/processed/products.csv"


# -----------------------------
# LOAD CUSTOMERS
# -----------------------------
def load_customers():
    print("Loading customers...")

    df = pd.read_csv(CUSTOMERS_PATH)

    # Remove null IDs
    df = df.dropna(subset=["customer_id"])

    # Remove duplicates
    df = df.drop_duplicates(subset=["customer_id"])

    df.to_sql(
        name="customers",
        con=engine,
        if_exists="append",
        index=False
    )

    print("Customers loaded successfully")


# -----------------------------
# LOAD PRODUCTS
# -----------------------------
def load_products():
    print("Loading products...")

    df = pd.read_csv(PRODUCTS_PATH)

    # Remove null product IDs
    df = df.dropna(subset=["product_id"])

    # Remove duplicates
    df = df.drop_duplicates(subset=["product_id"])

    df.to_sql(
        name="products",
        con=engine,
        if_exists="append",
        index=False
    )

    print("Products loaded successfully")


# -----------------------------
# LOAD ORDERS
# -----------------------------
def load_orders():
    print("Loading orders...")

    df = pd.read_csv(ORDERS_PATH)

    # -----------------------------
    # Remove null order IDs
    # -----------------------------
    df = df.dropna(subset=["order_id"])

    # -----------------------------
    # Remove duplicate orders
    # -----------------------------
    df = df.drop_duplicates(subset=["order_id"])

    # -----------------------------
    # Convert datetime columns
    # -----------------------------
    datetime_cols = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]

    for col in datetime_cols:
        df[col] = pd.to_datetime(df[col], errors="coerce")

    # -----------------------------
    # Remove rows with missing customer_id
    # -----------------------------
    df = df.dropna(subset=["customer_id"])

    # -----------------------------
    # Insert into database
    # -----------------------------
    df.to_sql(
        name="orders",
        con=engine,
        if_exists="append",
        index=False
    )

    print("Orders loaded successfully")

# -----------------------------
# LOAD ORDER ITEMS
# -----------------------------
def load_order_items():
    print("Loading order_items...")

    df = pd.read_csv(ORDER_ITEMS_PATH)

    # -----------------------------
    # Remove null critical columns
    # -----------------------------
    df = df.dropna(subset=["order_id", "product_id"])

    # -----------------------------
    # Remove duplicates
    # -----------------------------
    df = df.drop_duplicates()

    # -----------------------------
    # Ensure numeric columns are valid
    # -----------------------------
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df["freight_value"] = pd.to_numeric(df["freight_value"], errors="coerce")

    # Remove rows where price becomes invalid
    df = df.dropna(subset=["price"])

    # -----------------------------
    # Insert into database
    # -----------------------------
    df.to_sql(
        name="order_items",
        con=engine,
        if_exists="append",
        index=False
    )

    print("Order items loaded successfully")


# -----------------------------
# LOAD PAYMENTS
# -----------------------------
def load_payments():
    print("Loading payments...")

    df = pd.read_csv(PAYMENTS_PATH)

    # -----------------------------
    # Remove null order IDs
    # -----------------------------
    df = df.dropna(subset=["order_id"])

    # -----------------------------
    # Remove duplicates
    # -----------------------------
    df = df.drop_duplicates()

    # -----------------------------
    # Numeric conversions
    # -----------------------------
    df["payment_installments"] = pd.to_numeric(
        df["payment_installments"],
        errors="coerce"
    )

    df["payment_value"] = pd.to_numeric(
        df["payment_value"],
        errors="coerce"
    )

    # Remove invalid payment values
    df = df.dropna(subset=["payment_value"])

    # -----------------------------
    # Insert into database
    # -----------------------------
    df.to_sql(
        name="payments",
        con=engine,
        if_exists="append",
        index=False
    )

    print("Payments loaded successfully")


# -----------------------------
# MAIN EXECUTION
# -----------------------------
if __name__ == "__main__":

    try:
        load_customers()
        load_products()
        load_orders()
        load_order_items()
        load_payments()

        print("\nAll datasets loaded successfully.")

    except Exception as e:
        print("\nError while loading datasets:")
        print(e)