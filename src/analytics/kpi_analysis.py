import pandas as pd
from sqlalchemy import text

from src.database.db_connection import get_engine


engine = get_engine()


# =====================================================
# KPI ANALYTICS
# =====================================================

def get_kpis():

    query = text("""
        SELECT
            (SELECT ROUND(SUM(payment_value), 2) FROM payments) AS total_revenue,

            (SELECT COUNT(DISTINCT order_id) FROM orders) AS total_orders,

            (SELECT COUNT(DISTINCT customer_id) FROM customers) AS total_customers,

            (SELECT ROUND(AVG(payment_value), 2) FROM payments) AS average_order_value,

            (SELECT ROUND(AVG(delivery_days), 2) FROM orders WHERE delivery_days IS NOT NULL) AS avg_delivery_days
    """)

    df = pd.read_sql(query, engine)

    return df.to_dict(orient="records")[0]