import pandas as pd
from sqlalchemy import create_engine
from datetime import datetime

# -----------------------------
# DATABASE CONNECTION
# -----------------------------

username = "root"
password = "root123"
host = "localhost"
database = "retail_analytics"

engine = create_engine(
    f"mysql+pymysql://{username}:{password}@{host}/{database}"
)

# -----------------------------
# LOAD DATA
# -----------------------------

query = """
SELECT
    o.customer_id,
    o.order_id,
    o.order_purchase_timestamp,
    oi.price
FROM orders o
JOIN order_items oi
ON o.order_id = oi.order_id
"""

df = pd.read_sql(query, engine)

print("Data loaded successfully!")

# -----------------------------
# PREPARE DATA
# -----------------------------

df['order_purchase_timestamp'] = pd.to_datetime(
    df['order_purchase_timestamp']
)

snapshot_date = df['order_purchase_timestamp'].max()

# -----------------------------
# CREATE RFM TABLE
# -----------------------------

rfm = df.groupby('customer_id').agg({

    'order_purchase_timestamp': lambda x:
        (snapshot_date - x.max()).days,

    'order_id': 'nunique',

    'price': 'sum'

}).reset_index()

# Rename columns

rfm.columns = [
    'customer_id',
    'Recency',
    'Frequency',
    'Monetary'
]

print(rfm.head())

# -----------------------------
# CREATE RFM SCORES
# -----------------------------

rfm['R_score'] = pd.qcut(
    rfm['Recency'],
    4,
    labels=[4,3,2,1]
)

rfm['F_score'] = pd.qcut(
    rfm['Frequency'].rank(method='first'),
    4,
    labels=[1,2,3,4]
)

rfm['M_score'] = pd.qcut(
    rfm['Monetary'],
    4,
    labels=[1,2,3,4]
)

# Combine scores

rfm['RFM_Score'] = (
    rfm['R_score'].astype(str) +
    rfm['F_score'].astype(str) +
    rfm['M_score'].astype(str)
)

# -----------------------------
# CUSTOMER SEGMENTS
# -----------------------------

def segment_customer(row):

    if row['RFM_Score'] == '444':
        return 'Best Customers'

    elif row['R_score'] == 4:
        return 'Recent Customers'

    elif row['F_score'] == 4:
        return 'Loyal Customers'

    elif row['M_score'] == 4:
        return 'Big Spenders'

    else:
        return 'Regular Customers'

rfm['Segment'] = rfm.apply(
    segment_customer,
    axis=1
)

print(rfm.head())

# -----------------------------
# SAVE OUTPUT
# -----------------------------

output_path = "data/processed/rfm_customers.csv"

rfm.to_csv(output_path, index=False)

print("RFM Analysis Completed!")
print(f"File saved at: {output_path}")