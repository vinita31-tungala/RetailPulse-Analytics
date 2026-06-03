# =====================================================
# dashboard/callbacks/filter_callbacks.py
# ENTERPRISE FILTER CALLBACKS
# FIXED VERSION
# =====================================================

from dash import (
    Input,
    Output
)

import pandas as pd

from dashboard.services.dashboard_service import (
    get_monthly_revenue,
    get_payment_analysis,
    get_revenue_by_state,
    get_top_customers,
    get_top_products
)

from dashboard.utils.filter_helpers import (
    apply_dashboard_filters
)

# =====================================================
# REGISTER CALLBACKS
# =====================================================

def register_filter_callbacks(app):

    # =================================================
    # REVENUE LABEL
    # =================================================

    @app.callback(
        Output("revenue-range-label", "children"),
        Input("revenue-slider", "value")
    )
    def update_revenue_label(value):

        if not value or len(value) != 2:
            return "Revenue Range: $0 - $0"

        return (
            f"Revenue Range: "
            f"${value[0]:,.0f} - ${value[1]:,.0f}"
        )

    # =================================================
    # FILTER STATUS
    # =================================================

    @app.callback(
        Output("filter-status-text", "children"),
        Input("year-filter", "value"),
        Input("payment-filter", "value"),
        Input("revenue-slider", "value")
    )
    def update_filter_status(
        selected_year,
        selected_payment,
        revenue_range
    ):

        if revenue_range is None:
            revenue_range = [0, 1000000]

        payment_text = (
            "All Payments"
            if selected_payment in [None, "all"]
            else str(selected_payment)
                .replace("_", " ")
                .title()
        )

        return (
            f"Active Filters → "
            f"Year: {selected_year} | "
            f"Payment: {payment_text} | "
            f"Revenue: "
            f"${revenue_range[0]:,.0f}"
            f" - "
            f"${revenue_range[1]:,.0f}"
        )

    # =================================================
    # GLOBAL FILTER STORE
    # =================================================

    @app.callback(
        Output("global-filter-store", "data"),
        Input("year-filter", "value"),
        Input("payment-filter", "value"),
        Input("revenue-slider", "value")
    )
    def update_global_filters(
        selected_year,
        selected_payment,
        revenue_range
    ):

        return {

            "year": selected_year,

            "payment_type": (
                None
                if selected_payment == "all"
                else selected_payment
            ),

            "revenue_range": revenue_range
        }

    # =================================================
    # FILTERED KPI STORE
    # =================================================

    @app.callback(
        Output("filtered-kpi-store", "data"),
        Input("global-filter-store", "data")
    )
    def update_filtered_kpis(filters):

        try:

            if not filters:
                filters = {}

            year = filters.get("year")
            payment_type = filters.get("payment_type")
            revenue_range = filters.get("revenue_range")

            # =========================================
            # LOAD DATA
            # =========================================

            revenue_df = get_monthly_revenue()
            payment_df = get_payment_analysis()
            state_df = get_revenue_by_state()
            customers_df = get_top_customers()
            products_df = get_top_products()

            # =========================================
            # APPLY FILTERS
            # =========================================

            revenue_df = apply_dashboard_filters(
                revenue_df,
                year=year,
                payment_type=payment_type,
                revenue_range=revenue_range
            )

            payment_df = apply_dashboard_filters(
                payment_df,
                year=year,
                payment_type=payment_type,
                revenue_range=revenue_range
            )

            state_df = apply_dashboard_filters(
                state_df,
                year=year,
                payment_type=payment_type,
                revenue_range=revenue_range
            )

            customers_df = apply_dashboard_filters(
                customers_df,
                year=year,
                payment_type=payment_type,
                revenue_range=revenue_range
            )

            products_df = apply_dashboard_filters(
                products_df,
                year=year,
                payment_type=payment_type,
                revenue_range=revenue_range
            )

            # =========================================
            # SAFE DATAFRAMES
            # =========================================

            revenue_df = (
                revenue_df
                if isinstance(revenue_df, pd.DataFrame)
                else pd.DataFrame()
            )

            customers_df = (
                customers_df
                if isinstance(customers_df, pd.DataFrame)
                else pd.DataFrame()
            )

            products_df = (
                products_df
                if isinstance(products_df, pd.DataFrame)
                else pd.DataFrame()
            )

            # =========================================
            # KPI VALUES
            # =========================================

            total_revenue = 0
            total_orders = 0
            total_customers = 0
            total_products = 0

            if (
                not revenue_df.empty
                and "revenue" in revenue_df.columns
            ):
                total_revenue = float(
                    revenue_df["revenue"].sum()
                )

                total_orders = len(revenue_df)

            if (
                not customers_df.empty
                and "customer_id" in customers_df.columns
            ):
                total_customers = int(
                    customers_df["customer_id"].nunique()
                )

            if (
                not products_df.empty
                and "product_id" in products_df.columns
            ):
                total_products = int(
                    products_df["product_id"].nunique()
                )

            return {

                "total_revenue": total_revenue,

                "total_orders": total_orders,

                "total_customers": total_customers,

                "total_products": total_products,

                "selected_year": year,

                "selected_payment": payment_type
            }

        except Exception as e:

            print(
                f"[FILTER CALLBACK ERROR] {e}"
            )

            return {

                "total_revenue": 0,
                "total_orders": 0,
                "total_customers": 0,
                "total_products": 0,
                "selected_year": None,
                "selected_payment": None
            }

    # =================================================
    # RESET FILTERS
    # =================================================

    @app.callback(
        Output("year-filter", "value"),
        Output("payment-filter", "value"),
        Output("revenue-slider", "value"),
        Input("reset-filters-btn", "n_clicks"),
        prevent_initial_call=True
    )
    def reset_dashboard_filters(n_clicks):

        return (
            2018,
            "all",
            [0, 1000000]
        )