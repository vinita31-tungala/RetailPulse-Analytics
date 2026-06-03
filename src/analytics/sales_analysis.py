import pandas as pd
from sqlalchemy import text
from src.database.db_connection import get_engine


engine = get_engine()


# =====================================================
# MONTHLY REVENUE ANALYSIS
# =====================================================

def get_monthly_revenue():
    """
    Returns monthly revenue trend.
    """

    query = text("""
        SELECT
            DATE_FORMAT(
                o.order_purchase_timestamp,
                '%Y-%m'
            ) AS month,

            ROUND(
                SUM(p.payment_value),
                2
            ) AS revenue

        FROM orders o

        INNER JOIN payments p
            ON o.order_id = p.order_id

        GROUP BY month

        ORDER BY month;
    """)

    df = pd.read_sql(query, engine)

    return df


# =====================================================
# TOP SELLING PRODUCTS
# =====================================================

def get_top_selling_products(limit=10):
    """
    Returns highest revenue generating products.
    """

    query = text(f"""
        SELECT
            oi.product_id,

            ROUND(
                SUM(oi.price),
                2
            ) AS total_sales,

            COUNT(*) AS total_orders

        FROM order_items oi

        GROUP BY oi.product_id

        ORDER BY total_sales DESC

        LIMIT {limit};
    """)

    df = pd.read_sql(query, engine)

    return df


# =====================================================
# DELIVERY PERFORMANCE
# =====================================================

def get_delivery_performance():
    """
    Returns delivery analytics.
    """

    query = text("""
        SELECT
            ROUND(
                AVG(delivery_days),
                2
            ) AS avg_delivery_days,

            MIN(delivery_days) AS fastest_delivery,

            MAX(delivery_days) AS slowest_delivery

        FROM orders

        WHERE delivery_days IS NOT NULL;
    """)

    df = pd.read_sql(query, engine)

    return df


# =====================================================
# REVENUE BY STATE
# =====================================================

def get_revenue_by_state(limit=10):
    """
    Returns top states by revenue.
    """

    query = text(f"""
        SELECT
            c.customer_state,

            ROUND(
                SUM(p.payment_value),
                2
            ) AS revenue

        FROM customers c

        INNER JOIN orders o
            ON c.customer_id = o.customer_id

        INNER JOIN payments p
            ON o.order_id = p.order_id

        GROUP BY c.customer_state

        ORDER BY revenue DESC

        LIMIT {limit};
    """)

    df = pd.read_sql(query, engine)

    return df


# =====================================================
# MAIN TESTING
# =====================================================

if __name__ == "__main__":

    print("\n========== MONTHLY REVENUE ==========\n")
    print(get_monthly_revenue().head())

    print("\n========== TOP PRODUCTS ==========\n")
    print(get_top_selling_products())

    print("\n========== DELIVERY PERFORMANCE ==========\n")
    print(get_delivery_performance())

    print("\n========== REVENUE BY STATE ==========\n")
    print(get_revenue_by_state())