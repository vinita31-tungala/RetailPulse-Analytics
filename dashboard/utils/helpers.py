# =========================================================
# IMPORTS
# =========================================================

import pandas as pd
from datetime import datetime


# =========================================================
# SAFE FLOAT CONVERTER
# =========================================================

def safe_float(value, default=0.0):

    try:
        if value is None:
            return default
        return float(value)

    except Exception:
        return default


# =========================================================
# SAFE INTEGER CONVERTER
# =========================================================

def safe_int(value, default=0):

    try:
        if value is None:
            return default
        return int(float(value))

    except Exception:
        return default


# =========================================================
# SAFE DIVIDE
# =========================================================

def safe_divide(a, b, default=0):

    try:
        a = float(a or 0)
        b = float(b or 0)

        if b == 0:
            return default

        return a / b

    except Exception:
        return default


# =========================================================
# EMPTY DATAFRAME CHECK
# =========================================================

def ensure_dataframe(data):

    if isinstance(data, pd.DataFrame):
        return data

    try:
        df = pd.DataFrame(data)

        if df.empty:
            return pd.DataFrame()

        return df

    except Exception:
        return pd.DataFrame()


# =========================================================
# EMPTY VALUE HANDLER
# =========================================================

def handle_empty(value, default="N/A"):

    if value is None:
        return default

    if isinstance(value, str) and not value.strip():
        return default

    return value


# =========================================================
# GENERATE TIMESTAMP
# =========================================================

def current_timestamp():

    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# =========================================================
# DICTIONARY MERGER
# =========================================================

def merge_dicts(base, updates):

    base = base or {}
    updates = updates or {}

    result = base.copy()
    result.update(updates)

    return result


# =========================================================
# FILTER DATAFRAME
# =========================================================

def filter_dataframe(dataframe, column, value):

    if dataframe is None or dataframe.empty:
        return pd.DataFrame()

    if value in [None, "", "all"]:
        return dataframe

    if column not in dataframe.columns:
        return dataframe

    return dataframe[dataframe[column] == value]


# =========================================================
# SORT DATAFRAME
# =========================================================

def sort_dataframe(dataframe, column, ascending=False):

    if dataframe is None or dataframe.empty:
        return pd.DataFrame()

    if column not in dataframe.columns:
        return dataframe

    return dataframe.sort_values(by=column, ascending=ascending)


# =========================================================
# PAGINATE DATAFRAME
# =========================================================

def paginate_dataframe(dataframe, page=1, page_size=10):

    if dataframe is None or dataframe.empty:
        return pd.DataFrame()

    start = max((page - 1) * page_size, 0)
    end = start + page_size

    return dataframe.iloc[start:end]


# =========================================================
# CALCULATE GROWTH
# =========================================================

def calculate_growth(current, previous):

    try:
        current = float(current or 0)
        previous = float(previous or 0)

        if previous == 0:
            return 0

        return round(((current - previous) / previous) * 100, 2)

    except Exception:
        return 0


# =========================================================
# KPI TREND INDICATOR
# =========================================================

def generate_trend_indicator(value):

    try:
        value = float(value or 0)

        if value > 0:
            return "up"

        if value < 0:
            return "down"

        return "neutral"

    except Exception:
        return "neutral"