import pandas as pd
from sqlalchemy import text

from src.database.db_connection import get_engine


engine = get_engine()


# =====================================================
# BUSINESS INSIGHTS
# =====================================================

def get_business_insights():

    query = text("""
        SELECT
            customer_state,
            ROUND(SUM(payment_value), 2) AS revenue
        FROM customers c
        JOIN orders o
            ON c.customer_id = o.customer_id
        JOIN payments p
            ON o.order_id = p.order_id
        GROUP BY customer_state
        ORDER BY revenue DESC
        LIMIT 5
    """)

    df = pd.read_sql(query, engine)

    return df