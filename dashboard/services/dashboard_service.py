# =====================================================
# dashboard/services/dashboard_service.py
# ENTERPRISE SERVICE LAYER
# STEP-2 DRILLDOWN ANALYTICS VERSION
# =====================================================

import pandas as pd

from dashboard.utils.api import (
    fetch_json,
    fetch_dataframe
)

# =====================================================
# SAFE DATAFRAME HELPER
# =====================================================

def _safe_df(df, fallback):

    try:

        if df is None:
            return pd.DataFrame(fallback)

        if not isinstance(df, pd.DataFrame):
            return pd.DataFrame(fallback)

        if df.empty:
            return pd.DataFrame(fallback)

        return df.copy()

    except Exception as e:

        print(f"[SERVICE ERROR] {e}")

        return pd.DataFrame(fallback)

# =====================================================
# KPI SERVICE
# =====================================================

def get_kpis():

    try:

        data = fetch_json("kpis")

        if data is None:
            return {}

        return data

    except Exception as e:

        print(f"[KPI SERVICE ERROR] {e}")

        return {}

# =====================================================
# MONTHLY REVENUE
# =====================================================

def get_monthly_revenue():

    return _safe_df(

        fetch_dataframe("monthly-revenue"),

        {
            "month": ["No Data"],
            "revenue": [0]
        }
    )

# =====================================================
# PAYMENT ANALYSIS
# =====================================================

def get_payment_analysis():

    return _safe_df(

        fetch_dataframe("payment-analysis"),

        {
            "payment_type": ["unknown"],
            "total_revenue": [0]
        }
    )

# =====================================================
# REVENUE BY STATE
# =====================================================

def get_revenue_by_state():

    return _safe_df(

        fetch_dataframe("revenue-by-state"),

        {
            "customer_state": ["N/A"],
            "revenue": [0]
        }
    )

# =====================================================
# TOP PRODUCTS
# STEP-2 UPDATED
# =====================================================

def get_top_products():

    df = _safe_df(

        fetch_dataframe("top-products"),

        {
            "product_id": ["NO_DATA"],
            "total_sales": [0]
        }
    )

    # =================================================
    # COLUMN SAFETY
    # =================================================

    required_columns = [

        "product_id",

        "total_sales"
    ]

    for col in required_columns:

        if col not in df.columns:

            df[col] = (
                0 if col == "total_sales"
                else "NO_DATA"
            )

    # =================================================
    # OPTIONAL DRILLDOWN COLUMNS
    # =================================================

    optional_columns = {

        "payment_type": "unknown",

        "order_year": 2018,

        "category": "General",

        "customer_state": "N/A",

        "order_id": "UNKNOWN_ORDER"
    }

    for col, default_value in optional_columns.items():

        if col not in df.columns:

            df[col] = default_value

    # =================================================
    # CLEANING
    # =================================================

    df["product_id"] = (

        df["product_id"]

        .astype(str)

        .str.strip()
    )

    df["total_sales"] = pd.to_numeric(

        df["total_sales"],

        errors="coerce"

    ).fillna(0)

    df["payment_type"] = (

        df["payment_type"]

        .astype(str)

        .str.lower()

        .str.strip()
    )

    df["order_year"] = pd.to_numeric(

        df["order_year"],

        errors="coerce"

    ).fillna(2018)

    # =================================================
    # SHORT PRODUCT ID
    # =================================================

    df["short_product_id"] = (

        df["product_id"]

        .astype(str)

        .str[:14]
    )

    return df

# =====================================================
# TOP CUSTOMERS
# STEP-2 UPDATED
# =====================================================

def get_top_customers():

    df = _safe_df(

        fetch_dataframe("top-customers"),

        {
            "customer_id": ["NO_DATA"],
            "customer_state": ["N/A"],
            "payment_value": [0]
        }
    )

    # =================================================
    # REQUIRED COLUMNS
    # =================================================

    required_columns = [

        "customer_id",

        "customer_state",

        "payment_value"
    ]

    for col in required_columns:

        if col not in df.columns:

            df[col] = (
                0 if col == "payment_value"
                else "N/A"
            )

    # =================================================
    # OPTIONAL DRILLDOWN COLUMNS
    # =================================================

    optional_columns = {

        "payment_type": "unknown",

        "year": 2018,

        "order_id": "UNKNOWN_ORDER",

        "customer_city": "UNKNOWN_CITY"
    }

    for col, default_value in optional_columns.items():

        if col not in df.columns:

            df[col] = default_value

    # =================================================
    # CLEAN DATA
    # =================================================

    df["customer_id"] = (

        df["customer_id"]

        .astype(str)

        .str.strip()
    )

    df["customer_state"] = (

        df["customer_state"]

        .astype(str)

        .str.upper()

        .str.strip()
    )

    df["payment_type"] = (

        df["payment_type"]

        .astype(str)

        .str.lower()

        .str.strip()
    )

    df["payment_value"] = pd.to_numeric(

        df["payment_value"],

        errors="coerce"

    ).fillna(0)

    df["year"] = pd.to_numeric(

        df["year"],

        errors="coerce"

    ).fillna(2018)

    return df

# =====================================================
# STATE DRILLDOWN SERVICE
# STEP-2 NEW
# =====================================================

def get_state_drilldown(state_name):

    customers_df = get_top_customers()

    filtered_df = customers_df[

        customers_df["customer_state"]

        == str(state_name).upper()
    ]

    return _safe_df(

        filtered_df,

        {
            "customer_id": ["NO_DATA"],
            "customer_state": [state_name],
            "payment_value": [0]
        }
    )

# =====================================================
# PRODUCT DRILLDOWN SERVICE
# STEP-2 NEW
# =====================================================

def get_product_drilldown(product_id):

    products_df = get_top_products()

    filtered_df = products_df[

        products_df["short_product_id"]

        == str(product_id)
    ]

    return _safe_df(

        filtered_df,

        {
            "product_id": [product_id],
            "total_sales": [0]
        }
    )

# =====================================================
# PAYMENT TYPE DRILLDOWN
# STEP-2 NEW
# =====================================================

def get_payment_type_drilldown(payment_type):

    customers_df = get_top_customers()

    filtered_df = customers_df[

        customers_df["payment_type"]

        == str(payment_type).lower()
    ]

    return _safe_df(

        filtered_df,

        {
            "customer_id": ["NO_DATA"],
            "payment_type": [payment_type],
            "payment_value": [0]
        }
    )