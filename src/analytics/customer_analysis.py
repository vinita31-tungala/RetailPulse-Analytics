import pandas as pd
from sqlalchemy import text
from src.database.db_connection import get_engine


engine = get_engine()


# =====================================================
# TOP CUSTOMERS BY SPENDING
# =====================================================

def get_top_customers(limit=10):
    """
    Returns customers with highest spending.
    """

    query = text(f"""
        SELECT
            c.customer_id,

            c.customer_city,

            c.customer_state,

            ROUND(
                SUM(p.payment_value),
                2
            ) AS total_spent,

            COUNT(DISTINCT o.order_id) AS total_orders

        FROM customers c

        INNER JOIN orders o
            ON c.customer_id = o.customer_id

        INNER JOIN payments p
            ON o.order_id = p.order_id

        GROUP BY
            c.customer_id,
            c.customer_city,
            c.customer_state

        ORDER BY total_spent DESC

        LIMIT {limit};
    """)

    df = pd.read_sql(query, engine)

    return df


# =====================================================
# CUSTOMER DISTRIBUTION BY STATE
# =====================================================

def get_customer_distribution():
    """
    Returns customer distribution across states.
    """

    query = text("""
        SELECT
            customer_state,

            COUNT(*) AS total_customers

        FROM customers

        GROUP BY customer_state

        ORDER BY total_customers DESC;
    """)

    df = pd.read_sql(query, engine)

    return df


# =====================================================
# REPEAT CUSTOMERS
# =====================================================

def get_repeat_customers(limit=10):
    """
    Returns customers with multiple orders.
    """

    query = text(f"""
        SELECT
            c.customer_id,

            c.customer_city,

            c.customer_state,

            COUNT(o.order_id) AS total_orders

        FROM customers c

        INNER JOIN orders o
            ON c.customer_id = o.customer_id

        GROUP BY
            c.customer_id,
            c.customer_city,
            c.customer_state

        HAVING COUNT(o.order_id) > 1

        ORDER BY total_orders DESC

        LIMIT {limit};
    """)

    df = pd.read_sql(query, engine)

    return df


# =====================================================
# MAIN TESTING
# =====================================================

if __name__ == "__main__":

    print("\n========== TOP CUSTOMERS ==========\n")
    print(get_top_customers())

    print("\n========== CUSTOMER DISTRIBUTION ==========\n")
    print(get_customer_distribution().head())

    print("\n========== REPEAT CUSTOMERS ==========\n")
    print(get_repeat_customers())