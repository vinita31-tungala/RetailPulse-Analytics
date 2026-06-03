import pandas as pd
from sqlalchemy import text

from src.database.db_connection import get_engine


engine = get_engine()


# =====================================================
# TOP PRODUCTS
# =====================================================

def get_top_products():

    query = text("""
        SELECT
            product_id,
            ROUND(SUM(price), 2) AS total_sales,
            COUNT(order_id) AS total_orders
        FROM order_items
        GROUP BY product_id
        ORDER BY total_sales DESC
        LIMIT 10
    """)

    df = pd.read_sql(query, engine)

    return df


# =====================================================
# LOW PERFORMING PRODUCTS
# =====================================================

def get_low_products():

    query = text("""
        SELECT
            product_id,
            ROUND(SUM(price), 2) AS total_sales
        FROM order_items
        GROUP BY product_id
        ORDER BY total_sales ASC
        LIMIT 10
    """)

    df = pd.read_sql(query, engine)

    return df


# =====================================================
# PRODUCT REVENUE
# =====================================================

def get_product_revenue():

    query = text("""
        SELECT
            ROUND(SUM(price), 2) AS revenue
        FROM order_items
    """)

    df = pd.read_sql(query, engine)

    return df