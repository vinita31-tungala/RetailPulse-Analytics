import pandas as pd
from sqlalchemy import text

from src.database.db_connection import get_engine

engine = get_engine()


# =====================================================
# MONTHLY ORDERS
# =====================================================

def get_monthly_orders():

    query = text("""
        SELECT
            DATE_FORMAT(order_purchase_timestamp, '%Y-%m') AS month,
            COUNT(order_id) AS total_orders
        FROM orders
        GROUP BY month
        ORDER BY month
    """)

    return pd.read_sql(query, engine)


# =====================================================
# ORDER STATUS
# =====================================================

def get_order_status_distribution():

    query = text("""
        SELECT
            order_status,
            COUNT(*) AS total_orders
        FROM orders
        GROUP BY order_status
        ORDER BY total_orders DESC
    """)

    return pd.read_sql(query, engine)


# =====================================================
# DELIVERY PERFORMANCE
# =====================================================

def get_delivery_performance():

    query = text("""
        SELECT
            ROUND(AVG(delivery_days), 2) AS avg_delivery_days,
            MAX(delivery_days) AS max_delivery_days,
            MIN(delivery_days) AS min_delivery_days
        FROM orders
        WHERE delivery_days IS NOT NULL
    """)

    return pd.read_sql(query, engine)


# =====================================================
# DELAYED ORDERS  (THIS WAS MISSING — FIXED NOW)
# =====================================================

def get_delayed_orders():

    query = text("""
        SELECT
            COUNT(*) AS delayed_orders
        FROM orders
        WHERE delivery_days > 7
    """)

    return pd.read_sql(query, engine)