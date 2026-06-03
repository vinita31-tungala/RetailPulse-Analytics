import pandas as pd

from sqlalchemy import create_engine


engine = create_engine(
    "mysql+pymysql://root:root123@localhost:3306/retail_analytics"
)

rfm = pd.read_csv(
    "data/processed/rfm_customer_segments.csv"
)

rfm.to_sql(
    'rfm_segments',
    engine,
    if_exists='replace',
    index=False
)

print("RFM table loaded successfully!")