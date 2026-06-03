import pandas as pd
from sqlalchemy import text

from src.database.db_connection import get_engine


engine = get_engine()


# =====================================================
# PAYMENT ANALYSIS
# =====================================================

def get_payment_analysis():

    query = text("""
        SELECT
            payment_type,
            ROUND(SUM(payment_value), 2) AS total_revenue,
            COUNT(*) AS total_transactions
        FROM payments
        GROUP BY payment_type
        ORDER BY total_revenue DESC
    """)

    df = pd.read_sql(query, engine)

    return df