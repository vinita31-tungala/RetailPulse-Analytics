import pandas as pd
import matplotlib.pyplot as plt
from sqlalchemy import create_engine
import os

# =====================================================
# DATABASE CONNECTION
# =====================================================

print("Connecting database...")

engine = create_engine(
    "mysql+pymysql://root:root123@localhost/retail_db"
)

print("Database connected successfully.")

# =====================================================
# OUTPUT DIRECTORY
# =====================================================

os.makedirs("outputs", exist_ok=True)

# =====================================================
# HELPER FUNCTION
# =====================================================

def check_empty(df, chart_name):
    print(f"\nChecking data for {chart_name}...")
    print(df.head())
    print(f"Shape: {df.shape}")

    if df.empty:
        print(f"WARNING: No data found for {chart_name}")
        return False

    return True

# =====================================================
# 1. MONTHLY SALES TREND
# =====================================================

print("\nGenerating Monthly Sales Trend...")

monthly_sales_query = """
SELECT
    DATE_FORMAT(o.order_purchase_timestamp, '%%Y-%%m') AS month,
    ROUND(SUM(oi.price), 2) AS revenue
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY month
ORDER BY month;
"""

monthly_sales = pd.read_sql(monthly_sales_query, engine)

if check_empty(monthly_sales, "Monthly Sales Trend"):

    monthly_sales['revenue'] = monthly_sales['revenue'].astype(float)

    plt.figure(figsize=(12, 6))

    plt.plot(
        monthly_sales['month'],
        monthly_sales['revenue'],
        marker='o'
    )

    plt.xticks(rotation=45)
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")

    plt.tight_layout()
    plt.savefig("outputs/monthly_sales_trend.png")
    plt.close()

    print("Monthly sales trend chart saved.")

# =====================================================
# 2. TOP 10 STATES BY REVENUE
# =====================================================

print("\nGenerating Top States Revenue Chart...")

state_revenue_query = """
SELECT
    c.customer_state,
    ROUND(SUM(oi.price), 2) AS revenue
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY c.customer_state
ORDER BY revenue DESC
LIMIT 10;
"""

state_revenue = pd.read_sql(state_revenue_query, engine)

if check_empty(state_revenue, "Top States Revenue"):

    state_revenue['revenue'] = state_revenue['revenue'].astype(float)

    plt.figure(figsize=(10, 6))

    plt.bar(
        state_revenue['customer_state'],
        state_revenue['revenue']
    )

    plt.title("Top 10 States by Revenue")
    plt.xlabel("State")
    plt.ylabel("Revenue")

    plt.tight_layout()
    plt.savefig("outputs/top_states_revenue.png")
    plt.close()

    print("Top states revenue chart saved.")

# =====================================================
# 3. PAYMENT TYPE DISTRIBUTION
# =====================================================

print("\nGenerating Payment Distribution Chart...")

payment_query = """
SELECT
    payment_type,
    COUNT(*) AS total_transactions
FROM payments
GROUP BY payment_type;
"""

payment_data = pd.read_sql(payment_query, engine)

if check_empty(payment_data, "Payment Distribution"):

    plt.figure(figsize=(8, 8))

    plt.pie(
        payment_data['total_transactions'],
        labels=payment_data['payment_type'],
        autopct='%1.1f%%'
    )

    plt.title("Payment Type Distribution")

    plt.savefig("outputs/payment_distribution.png")
    plt.close()

    print("Payment distribution chart saved.")

# =====================================================
# 4. TOP PRODUCTS BY SALES (FIXED SECTION)
# =====================================================

print("\nGenerating Top Products Chart...")

product_query = """
SELECT 
    oi.product_id,
    COUNT(*) AS total_sales
FROM order_items oi
GROUP BY oi.product_id
ORDER BY total_sales DESC
LIMIT 10;
"""

product_data = pd.read_sql(product_query, engine)

if check_empty(product_data, "Top Products"):

    plt.figure(figsize=(12, 6))

    plt.barh(
        product_data['product_id'],
        product_data['total_sales']
    )

    plt.title("Top 10 Products by Sales")
    plt.xlabel("Sales")
    plt.ylabel("Product ID")

    plt.tight_layout()
    plt.savefig("outputs/top_products.png")
    plt.close()

    print("Top products chart saved.")

# =====================================================
# SUCCESS
# =====================================================

print("\nAll visualizations generated successfully!")