import os
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sqlalchemy import create_engine, text

# -----------------------------------
# CREATE OUTPUT FOLDER
# -----------------------------------

os.makedirs("data/processed", exist_ok=True)

# -----------------------------------
# DATABASE CONNECTION
# -----------------------------------

print("Connecting database...")

username = "root"
password = "root123"
host = "localhost"
database = "retail_analytics"

engine = create_engine(
    f"mysql+pymysql://{username}:{password}@{host}/{database}"
)

print("Database connected successfully!")

# -----------------------------------
# LOAD SALES DATA
# -----------------------------------

print("Loading sales data...")

query = text("""

SELECT
    DATE(o.order_purchase_timestamp) AS order_date,
    SUM(oi.price) AS daily_sales

FROM orders o

JOIN order_items oi
ON o.order_id = oi.order_id

GROUP BY order_date
ORDER BY order_date

""")

df = pd.read_sql(query, engine)

# -----------------------------------
# VALIDATE DATA
# -----------------------------------

if df.empty:
    raise ValueError(
        "No sales data found in database!"
    )

print("Sales data loaded successfully!")

print(df.head())

# -----------------------------------
# PREPARE DATA
# -----------------------------------

print("Preparing data...")

df['order_date'] = pd.to_datetime(
    df['order_date']
)

df = df.sort_values('order_date')

# Numeric sequence

df['day_number'] = range(len(df))

X = df[['day_number']]
y = df['daily_sales']

# -----------------------------------
# TRAIN MODEL
# -----------------------------------

print("Training forecasting model...")

model = LinearRegression()

model.fit(X, y)

print("Model trained successfully!")

# -----------------------------------
# FUTURE PREDICTIONS
# -----------------------------------

future_days = 30

future_day_numbers = pd.DataFrame({

    'day_number': range(
        len(df),
        len(df) + future_days
    )

})

future_predictions = model.predict(
    future_day_numbers
)

# Prevent negative predictions

future_predictions = [
    max(0, prediction)
    for prediction in future_predictions
]

# -----------------------------------
# FUTURE DATES
# -----------------------------------

last_date = df['order_date'].max()

future_dates = pd.date_range(

    start=last_date + pd.Timedelta(days=1),
    periods=future_days

)

# -----------------------------------
# FORECAST DATAFRAME
# -----------------------------------

forecast_df = pd.DataFrame({

    'forecast_date': future_dates,
    'predicted_sales': future_predictions

})

print("Forecast generated successfully!")

print(forecast_df.head())

# -----------------------------------
# SAVE CSV
# -----------------------------------

forecast_csv_path = (
    "data/processed/sales_forecast.csv"
)

forecast_df.to_csv(
    forecast_csv_path,
    index=False
)

print(
    f"Forecast CSV saved at: "
    f"{forecast_csv_path}"
)

# -----------------------------------
# CREATE VISUALIZATION
# -----------------------------------

print("Generating forecast chart...")

plt.figure(figsize=(12, 6))

plt.plot(
    df['order_date'],
    df['daily_sales'],
    label='Actual Sales'
)

plt.plot(
    forecast_df['forecast_date'],
    forecast_df['predicted_sales'],
    label='Forecast Sales'
)

plt.xlabel("Date")
plt.ylabel("Sales")

plt.title(
    "Retail Sales Forecast"
)

plt.legend()

# -----------------------------------
# SAVE CHART
# -----------------------------------

chart_path = (
    "data/processed/forecast_chart.png"
)

plt.savefig(chart_path)

print(
    f"Forecast chart saved at: "
    f"{chart_path}"
)

plt.show()

# -----------------------------------
# COMPLETE
# -----------------------------------

print(
    "Sales forecasting completed successfully!"
)