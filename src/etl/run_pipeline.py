print("Pipeline file started...")

from sqlalchemy import text

from extract import extract_data
from load import create_db_connection

from transform import (
    transform_orders,
    clean_customers,
    clean_products,
    clean_orders,
    clean_order_items,
    clean_payments
)


def run_pipeline():

    # =========================
    # EXTRACT
    # =========================
    print("Extracting data...")

    data = extract_data()

    # =========================
    # CLEANING
    # =========================
    print("Cleaning datasets...")

    data['customers'] = clean_customers(
        data['customers']
    )

    data['products'] = clean_products(
        data['products']
    )

    data['orders'] = clean_orders(
        data['orders']
    )

    data['order_items'] = clean_order_items(
        data['order_items']
    )

    data['payments'] = clean_payments(
        data['payments']
    )

    # =========================
    # REMOVE DUPLICATES
    # =========================
    print("Removing duplicates...")

    data['customers'] = data[
        'customers'
    ].drop_duplicates(
        subset=['customer_id']
    )

    data['products'] = data[
        'products'
    ].drop_duplicates(
        subset=['product_id']
    )

    data['orders'] = data[
        'orders'
    ].drop_duplicates(
        subset=['order_id']
    )

    # =========================
    # TRANSFORMATION
    # =========================
    print("Transforming orders dataset...")

    data['orders'] = transform_orders(
        data['orders']
    )

    # =========================
    # DATABASE CONNECTION
    # =========================
    print("Connecting database...")

    engine = create_db_connection()

    # =========================
    # REMOVE OLD TABLES
    # =========================
    print("Removing old tables...")

    with engine.connect() as conn:

        conn.execute(text("SET FOREIGN_KEY_CHECKS=0"))

        conn.execute(text(
            "DROP TABLE IF EXISTS payments"
        ))

        conn.execute(text(
            "DROP TABLE IF EXISTS order_items"
        ))

        conn.execute(text(
            "DROP TABLE IF EXISTS orders"
        ))

        conn.execute(text(
            "DROP TABLE IF EXISTS customers"
        ))

        conn.execute(text(
            "DROP TABLE IF EXISTS products"
        ))

        conn.execute(text("SET FOREIGN_KEY_CHECKS=1"))

        conn.commit()

    # =========================
    # LOAD CUSTOMERS
    # =========================
    print("Loading customers...")

    data['customers'].to_sql(
        'customers',
        engine,
        if_exists='replace',
        index=False
    )

    # =========================
    # LOAD PRODUCTS
    # =========================
    print("Loading products...")

    data['products'].to_sql(
        'products',
        engine,
        if_exists='replace',
        index=False
    )

    # =========================
    # LOAD ORDERS
    # =========================
    print("Loading orders...")

    data['orders'].to_sql(
        'orders',
        engine,
        if_exists='replace',
        index=False
    )

    # =========================
    # LOAD ORDER ITEMS
    # =========================
    print("Loading order items...")

    data['order_items'].to_sql(
        'order_items',
        engine,
        if_exists='replace',
        index=False
    )

    # =========================
    # LOAD PAYMENTS
    # =========================
    print("Loading payments...")

    data['payments'].to_sql(
        'payments',
        engine,
        if_exists='replace',
        index=False
    )

    # =========================
    # SUCCESS MESSAGE
    # =========================
    print("Pipeline executed successfully!")


if __name__ == "__main__":
    run_pipeline()