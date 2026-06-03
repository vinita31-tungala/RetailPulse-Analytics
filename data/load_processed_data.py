import os
import pandas as pd
from sqlalchemy import create_engine

BASE_DIR = os.path.dirname(__file__)

file_path = os.path.join(BASE_DIR, "processed", "products_table.csv")

engine = create_engine("mysql+pymysql://root:root123@localhost/retail_db")

print("Loading file:", file_path)

df = pd.read_csv(file_path)

print("Columns found:", df.columns)

df.to_sql(
    "products",
    con=engine,
    if_exists="replace",
    index=False
)

print("Products table successfully loaded.")