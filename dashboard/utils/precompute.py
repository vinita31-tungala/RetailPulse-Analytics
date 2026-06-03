# =====================================================
# dashboard/utils/precompute.py
# ENTERPRISE ANALYTICS PRECOMPUTATION ENGINE
# =====================================================

import pandas as pd

from dashboard.utils.api import (
    fetch_dataframe,
    fetch_json
)

from dashboard.utils.cache import (
    set_cache
)


# =====================================================
# SAFE CACHE WRITER
# =====================================================

def cache_dataset(key, value):

    try:

        set_cache(key, value)

        print(f"[CACHE READY] {key}")

    except Exception as e:

        print(
            f"[CACHE FAILED] {key} | {e}"
        )


# =====================================================
# SAFE DATAFRAME
# =====================================================

def safe_dataframe(df, fallback):

    try:

        if df is None:

            return pd.DataFrame(fallback)

        if not isinstance(df, pd.DataFrame):

            return pd.DataFrame(fallback)

        if df.empty:

            return pd.DataFrame(fallback)

        return df.copy()

    except Exception:

        return pd.DataFrame(fallback)


# =====================================================
# CLEAN NUMERIC COLUMN
# =====================================================

def clean_numeric_column(df, column):

    if column not in df.columns:

        df[column] = 0

    df[column] = pd.to_numeric(

        df[column],

        errors="coerce"

    ).fillna(0)

    return df


# =====================================================
# PRECOMPUTE KPI DATA
# =====================================================

def precompute_kpis():

    try:

        kpis = fetch_json("kpis")

        if not isinstance(kpis, dict):

            kpis = {}

        cache_dataset(
            "kpis",
            kpis
        )

        return kpis

    except Exception as e:

        print(
            f"[ERROR] KPI PRECOMPUTE FAILED: {e}"
        )

        fallback = {}

        cache_dataset(
            "kpis",
            fallback
        )

        return fallback


# =====================================================
# PRECOMPUTE MONTHLY REVENUE
# =====================================================

def precompute_monthly_revenue():

    try:

        revenue_df = fetch_dataframe(
            "monthly-revenue"
        )

        revenue_df = safe_dataframe(

            revenue_df,

            {
                "month": ["No Data"],
                "revenue": [0]
            }
        )

        revenue_df = clean_numeric_column(
            revenue_df,
            "revenue"
        )

        if "month" not in revenue_df.columns:

            revenue_df["month"] = "Unknown"

        revenue_df = revenue_df.sort_values(
            by="month"
        )

        revenue_df.reset_index(
            drop=True,
            inplace=True
        )

        cache_dataset(
            "monthly_revenue",
            revenue_df
        )

        return revenue_df

    except Exception as e:

        print(
            f"[ERROR] MONTHLY REVENUE PRECOMPUTE FAILED: {e}"
        )

        fallback = pd.DataFrame({

            "month": ["No Data"],
            "revenue": [0]
        })

        cache_dataset(
            "monthly_revenue",
            fallback
        )

        return fallback


# =====================================================
# PRECOMPUTE PAYMENT ANALYSIS
# =====================================================

def precompute_payment_analysis():

    try:

        payment_df = fetch_dataframe(
            "payment-analysis"
        )

        payment_df = safe_dataframe(

            payment_df,

            {
                "payment_type": ["No Data"],
                "total_revenue": [0]
            }
        )

        payment_df = clean_numeric_column(
            payment_df,
            "total_revenue"
        )

        if "payment_type" not in payment_df.columns:

            payment_df["payment_type"] = (
                "Unknown"
            )

        payment_df = payment_df.sort_values(

            by="total_revenue",

            ascending=False
        )

        payment_df.reset_index(
            drop=True,
            inplace=True
        )

        cache_dataset(
            "payment_analysis",
            payment_df
        )

        return payment_df

    except Exception as e:

        print(
            f"[ERROR] PAYMENT PRECOMPUTE FAILED: {e}"
        )

        fallback = pd.DataFrame({

            "payment_type": ["No Data"],
            "total_revenue": [0]
        })

        cache_dataset(
            "payment_analysis",
            fallback
        )

        return fallback


# =====================================================
# PRECOMPUTE STATE REVENUE
# =====================================================

def precompute_state_revenue():

    try:

        state_df = fetch_dataframe(
            "revenue-by-state"
        )

        state_df = safe_dataframe(

            state_df,

            {
                "customer_state": ["No Data"],
                "revenue": [0]
            }
        )

        state_df = clean_numeric_column(
            state_df,
            "revenue"
        )

        if "customer_state" not in state_df.columns:

            state_df["customer_state"] = (
                "Unknown"
            )

        state_df = state_df.sort_values(

            by="revenue",

            ascending=False
        )

        state_df.reset_index(
            drop=True,
            inplace=True
        )

        cache_dataset(
            "state_revenue",
            state_df
        )

        return state_df

    except Exception as e:

        print(
            f"[ERROR] STATE REVENUE PRECOMPUTE FAILED: {e}"
        )

        fallback = pd.DataFrame({

            "customer_state": ["No Data"],
            "revenue": [0]
        })

        cache_dataset(
            "state_revenue",
            fallback
        )

        return fallback


# =====================================================
# PRECOMPUTE PRODUCTS
# =====================================================

def precompute_products():

    try:

        products_df = fetch_dataframe(
            "top-products"
        )

        products_df = safe_dataframe(

            products_df,

            {
                "product_id": ["No Data"],
                "total_sales": [0]
            }
        )

        products_df = clean_numeric_column(
            products_df,
            "total_sales"
        )

        if "product_id" not in products_df.columns:

            products_df["product_id"] = (
                "Unknown"
            )

        products_df["short_product_id"] = (

            products_df["product_id"]

            .astype(str)

            .str[:12]
        )

        products_df = products_df.sort_values(

            by="total_sales",

            ascending=False
        )

        products_df.reset_index(
            drop=True,
            inplace=True
        )

        cache_dataset(
            "top_products",
            products_df
        )

        return products_df

    except Exception as e:

        print(
            f"[ERROR] PRODUCTS PRECOMPUTE FAILED: {e}"
        )

        fallback = pd.DataFrame({

            "product_id": ["No Data"],
            "total_sales": [0]
        })

        cache_dataset(
            "top_products",
            fallback
        )

        return fallback


# =====================================================
# PRECOMPUTE CUSTOMERS
# =====================================================

def precompute_customers():

    try:

        customers_df = fetch_dataframe(
            "top-customers"
        )

        customers_df = safe_dataframe(

            customers_df,

            {
                "customer_id": ["No Data"],
                "customer_state": ["N/A"],
                "payment_value": [0]
            }
        )

        customers_df = clean_numeric_column(
            customers_df,
            "payment_value"
        )

        required_columns = [

            "customer_id",
            "customer_state"
        ]

        for column in required_columns:

            if column not in customers_df.columns:

                customers_df[column] = (
                    "Unknown"
                )

        customers_df["customer_id"] = (
            customers_df["customer_id"]
            .astype(str)
        )

        customers_df["customer_state"] = (
            customers_df["customer_state"]
            .astype(str)
        )

        state_summary = (

            customers_df.groupby(

                "customer_state",

                as_index=False
            )

            .agg(

                total_customers=(
                    "customer_id",
                    "nunique"
                ),

                total_revenue=(
                    "payment_value",
                    "sum"
                )
            )

            .sort_values(

                by="total_customers",

                ascending=False
            )

            .reset_index(drop=True)
        )

        cache_dataset(
            "customers",
            customers_df
        )

        cache_dataset(
            "customer_state_summary",
            state_summary
        )

        return customers_df

    except Exception as e:

        print(
            f"[ERROR] CUSTOMERS PRECOMPUTE FAILED: {e}"
        )

        fallback = pd.DataFrame({

            "customer_id": ["No Data"],
            "customer_state": ["N/A"],
            "payment_value": [0]
        })

        cache_dataset(
            "customers",
            fallback
        )

        cache_dataset(
            "customer_state_summary",
            fallback
        )

        return fallback


# =====================================================
# RUN ALL PRECOMPUTATIONS
# =====================================================

def run_precomputations():

    print("\n===================================")
    print("RUNNING ANALYTICS PRECOMPUTATIONS")
    print("===================================\n")

    precompute_kpis()

    precompute_monthly_revenue()

    precompute_payment_analysis()

    precompute_state_revenue()

    precompute_products()

    precompute_customers()

    print("\n===================================")
    print("PRECOMPUTATION COMPLETED")
    print("===================================\n")