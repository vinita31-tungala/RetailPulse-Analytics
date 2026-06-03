# =====================================================
# dashboard/utils/filter_helpers.py
# ENTERPRISE FILTER ENGINE
# FIXED + HARDENED VERSION
# =====================================================

import pandas as pd

# =====================================================
# SAFE DATAFRAME
# =====================================================

def safe_dataframe(df):

    if df is None:
        return pd.DataFrame()

    if not isinstance(df, pd.DataFrame):
        return pd.DataFrame()

    if df.empty:
        return pd.DataFrame()

    return df.copy()

# =====================================================
# SAFE COLUMN CHECK
# =====================================================

def has_column(df, column_name):
    return column_name in df.columns

# =====================================================
# SAFE LIST CHECK (NEW - IMPORTANT)
# =====================================================

def is_valid_filter(value):
    """
    Ensures value is not DataFrame/Series/invalid object
    """
    if value is None:
        return False

    if isinstance(value, (pd.DataFrame, pd.Series)):
        return False

    if value in ["", "all"]:
        return False

    if isinstance(value, list) and len(value) == 0:
        return False

    return True

# =====================================================
# FILTER BY YEAR
# =====================================================

def filter_by_year(df, selected_years, date_column="order_purchase_timestamp"):

    df = safe_dataframe(df)

    if df.empty or not is_valid_filter(selected_years):
        return df

    direct_year_columns = ["year", "order_year"]

    for col in direct_year_columns:

        if col in df.columns:

            df[col] = pd.to_numeric(df[col], errors="coerce")

            if isinstance(selected_years, list):

                df = df[df[col].isin(selected_years)]

            else:

                df = df[df[col] == selected_years]

            return df

    if not has_column(df, date_column):
        return df

    try:

        df[date_column] = pd.to_datetime(df[date_column], errors="coerce")

        if isinstance(selected_years, list):
            df = df[df[date_column].dt.year.isin(selected_years)]
        else:
            df = df[df[date_column].dt.year == selected_years]

        return df

    except Exception:
        return df

# =====================================================
# FILTER BY STATE
# =====================================================

def filter_by_state(df, selected_states, state_column="customer_state"):

    df = safe_dataframe(df)

    if df.empty or not is_valid_filter(selected_states):
        return df

    if not has_column(df, state_column):
        return df

    try:

        if not isinstance(selected_states, list):
            selected_states = [selected_states]

        df[state_column] = (
            df[state_column].astype(str).str.upper().str.strip()
        )

        selected_states = [
            str(x).upper().strip()
            for x in selected_states
        ]

        return df[df[state_column].isin(selected_states)]

    except Exception:
        return df

# =====================================================
# FILTER BY PAYMENT TYPE
# =====================================================

def filter_by_payment(df, selected_payments, payment_column="payment_type"):

    df = safe_dataframe(df)

    if df.empty or not is_valid_filter(selected_payments):
        return df

    if not has_column(df, payment_column):
        return df

    try:

        if not isinstance(selected_payments, list):
            selected_payments = [selected_payments]

        df[payment_column] = (
            df[payment_column].astype(str).str.lower().str.strip()
        )

        selected_payments = [
            str(x).lower().strip()
            for x in selected_payments
        ]

        return df[df[payment_column].isin(selected_payments)]

    except Exception:
        return df

# =====================================================
# FILTER BY PRODUCT
# =====================================================

def filter_by_product(df, selected_products, product_column="product_category_name"):

    df = safe_dataframe(df)

    if df.empty or not is_valid_filter(selected_products):
        return df

    if not has_column(df, product_column):
        return df

    try:

        if not isinstance(selected_products, list):
            selected_products = [selected_products]

        return df[df[product_column].astype(str).isin(selected_products)]

    except Exception:
        return df

# =====================================================
# FILTER BY REVENUE RANGE (FIXED CRITICAL BUG)
# =====================================================

def filter_by_revenue_range(df, revenue_range, revenue_column="payment_value"):

    df = safe_dataframe(df)

    # ❗ CRITICAL FIX: prevent DataFrame/Series being treated as truth
    if not isinstance(revenue_range, (list, tuple)) or len(revenue_range) != 2:
        return df

    if df.empty:
        return df

    possible_columns = [
        revenue_column,
        "payment_value",
        "revenue",
        "total_sales",
        "total_revenue"
    ]

    detected_column = next((col for col in possible_columns if col in df.columns), None)

    if not detected_column:
        return df

    try:

        min_revenue, max_revenue = revenue_range

        df[detected_column] = pd.to_numeric(df[detected_column], errors="coerce").fillna(0)

        return df[
            (df[detected_column] >= min_revenue) &
            (df[detected_column] <= max_revenue)
        ]

    except Exception:
        return df

# =====================================================
# APPLY ALL FILTERS
# =====================================================

def apply_all_filters(
    df,
    years=None,
    states=None,
    payments=None,
    products=None,
    revenue_range=None,
    date_column="order_purchase_timestamp",
    state_column="customer_state",
    payment_column="payment_type",
    product_column="product_category_name",
    revenue_column="payment_value"
):

    df = safe_dataframe(df)

    if df.empty:
        return df

    df = filter_by_year(df, years, date_column)
    df = filter_by_state(df, states, state_column)
    df = filter_by_payment(df, payments, payment_column)
    df = filter_by_product(df, products, product_column)
    df = filter_by_revenue_range(df, revenue_range, revenue_column)

    return df

# =====================================================
# GLOBAL FILTER WRAPPER (HARDENED)
# =====================================================

def apply_dashboard_filters(
    df,
    year=None,
    payment_type=None,
    revenue_range=None,
    states=None,
    products=None,
    *args,
    **kwargs
):

    df = safe_dataframe(df)

    if df.empty:
        return df

    if is_valid_filter(year):
        df = filter_by_year(df, year)

    if is_valid_filter(payment_type):
        df = filter_by_payment(df, payment_type)

    if is_valid_filter(states):
        df = filter_by_state(df, states)

    if is_valid_filter(products):
        df = filter_by_product(df, products)

    if isinstance(revenue_range, (list, tuple)):
        df = filter_by_revenue_range(df, revenue_range)

    return df

# =====================================================
# DROPDOWN OPTIONS
# =====================================================

def create_dropdown_options(df, column_name):

    df = safe_dataframe(df)

    if df.empty or not has_column(df, column_name):
        return []

    try:

        unique_values = sorted(df[column_name].dropna().astype(str).unique())

        return [
            {"label": v, "value": v}
            for v in unique_values
        ]

    except Exception:
        return []

# =====================================================
# FORMAT REVENUE RANGE
# =====================================================

def format_revenue_range(range_values):

    try:

        min_value = int(range_values[0])
        max_value = int(range_values[1])

        return f"${min_value:,.0f} - ${max_value:,.0f}"

    except Exception:

        return "$0 - $1,000,000"