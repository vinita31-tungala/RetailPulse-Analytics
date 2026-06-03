# =====================================================
# DASHBOARD CALLBACKS (STEP-3 REFACTORED CLEAN VERSION)
# =====================================================

from dash import Input, Output
import plotly.express as px
import pandas as pd

from dashboard.services.dashboard_service import (
    get_revenue_by_state,
    get_payment_analysis,
    get_top_products,
    get_monthly_revenue
)


# =====================================================
# COMMON LAYOUT
# =====================================================

COMMON_LAYOUT = dict(
    template="plotly_white",
    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#F9FAFB",
    font=dict(
        family="Segoe UI",
        size=13,
        color="#111827"
    ),
    margin=dict(l=25, r=25, t=60, b=45),
    legend=dict(
        orientation="h",
        y=-0.2,
        x=0.5,
        xanchor="center"
    )
)


# =====================================================
# REGISTER CALLBACKS
# =====================================================

def register_dashboard_callbacks(app):

    @app.callback(
        Output("revenue-chart", "figure"),
        Output("payment-chart", "figure"),
        Output("state-chart", "figure"),
        Output("products-chart", "figure"),

        Input("payment-filter", "value"),
        Input("revenue-slider", "value"),

        prevent_initial_call=True
    )
    def update_dashboard(selected_payment, revenue_range):

        # =================================================
        # LOAD DATA (FROM SERVICE LAYER - CLEAN ARCHITECTURE)
        # =================================================

        revenue_df = get_monthly_revenue()
        payment_df = get_payment_data()
        state_df = get_state_data()
        products_df = get_top_products()

        # =================================================
        # SAFE DEFAULTS
        # =================================================

        if revenue_df is None or revenue_df.empty:
            revenue_df = pd.DataFrame({"month": ["No Data"], "revenue": [0]})

        if payment_df is None or payment_df.empty:
            payment_df = pd.DataFrame({"payment_type": ["No Data"], "total_revenue": [0]})

        if state_df is None or state_df.empty:
            state_df = pd.DataFrame({"customer_state": ["No Data"], "revenue": [0]})

        if products_df is None or products_df.empty:
            products_df = pd.DataFrame({"product_id": ["No Data"], "total_sales": [0]})

        # =================================================
        # REVENUE RANGE FILTER
        # =================================================

        min_rev, max_rev = 0, float("inf")

        if isinstance(revenue_range, (list, tuple)) and len(revenue_range) == 2:
            min_rev, max_rev = revenue_range

        if "revenue" in state_df.columns:
            state_df = state_df[
                (state_df["revenue"] >= min_rev) &
                (state_df["revenue"] <= max_rev)
            ]

        # =================================================
        # PAYMENT FILTER
        # =================================================

        if (
            selected_payment
            and selected_payment != "all"
            and "payment_type" in payment_df.columns
        ):
            payment_df = payment_df[
                payment_df["payment_type"] == selected_payment
            ]

        # =================================================
        # REVENUE CHART
        # =================================================

        revenue_fig = px.line(
            revenue_df,
            x="month",
            y="revenue",
            markers=True,
            title="Monthly Revenue Trend"
        )

        revenue_fig.update_traces(line=dict(width=4, color="#2563EB"), marker=dict(size=8))
        revenue_fig.update_layout(**COMMON_LAYOUT, height=420)

        # =================================================
        # PAYMENT CHART
        # =================================================

        payment_fig = px.pie(
            payment_df,
            names="payment_type",
            values="total_revenue",
            hole=0.55,
            title="Payment Distribution"
        )

        payment_fig.update_traces(textposition="inside", textinfo="percent+label")
        payment_fig.update_layout(**COMMON_LAYOUT, height=420)

        # =================================================
        # STATE CHART
        # =================================================

        state_fig = px.bar(
            state_df,
            x="customer_state",
            y="revenue",
            text_auto=True,
            title="Revenue by State"
        )

        state_fig.update_traces(marker_color="#7C3AED")
        state_fig.update_layout(**COMMON_LAYOUT, height=420)

        # =================================================
        # PRODUCTS CHART
        # =================================================

        products_fig = px.bar(
            products_df.head(10),
            x="product_id",
            y="total_sales",
            text_auto=True,
            title="Top Selling Products"
        )

        products_fig.update_traces(marker_color="#10B981")
        products_fig.update_layout(**COMMON_LAYOUT, height=420)

        # =================================================
        # RETURN FIGURES
        # =================================================

        return revenue_fig, payment_fig, state_fig, products_fig