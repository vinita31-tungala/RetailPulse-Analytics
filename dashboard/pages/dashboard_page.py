# =====================================================
# dashboard/pages/dashboard_page.py
# STEP-2 ENTERPRISE DASHBOARD (FIXED ARCHITECTURE)
# =====================================================

import pandas as pd
import plotly.express as px
import dash_bootstrap_components as dbc

from dash import html, dcc, dash_table

from dashboard.components.cards import create_kpi_card
from dashboard.components.loaders import create_page_loader

from dashboard.utils.formatting import (
    format_currency,
    format_number
)

from dashboard.services.dashboard_service import (
    get_kpis,
    get_monthly_revenue,
    get_payment_analysis,
    get_revenue_by_state,
    get_top_products
)

from dashboard.utils.filter_helpers import apply_dashboard_filters


# =====================================================
# COMMON STYLE
# =====================================================

COMMON_LAYOUT = dict(
    template="plotly_white",
    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#F8FAFC",
    font=dict(
        family="Inter, Segoe UI, sans-serif",
        size=13,
        color="#111827"
    ),
    margin=dict(l=24, r=24, t=70, b=50),
    autosize=True
)

# =====================================================
# SAFE DATAFRAME
# =====================================================

def safe_dataframe(df, fallback=None):

    if df is None:
        return pd.DataFrame() if fallback is None else pd.DataFrame(fallback)

    if not isinstance(df, pd.DataFrame):
        return pd.DataFrame() if fallback is None else pd.DataFrame(fallback)

    if df.empty:
        return pd.DataFrame() if fallback is None else pd.DataFrame(fallback)

    return df.copy()


# =====================================================
# CHART CARD
# =====================================================

def create_chart_card(title, figure, graph_id):

    return dbc.Card(
        dbc.CardBody(
            [
                html.Div(
                    [
                        html.H5(title, className="fw-bold mb-0"),
                        dbc.Badge("Live", color="success", className="px-3 py-2")
                    ],
                    style={
                        "display": "flex",
                        "justifyContent": "space-between",
                        "alignItems": "center",
                        "marginBottom": "12px"
                    }
                ),

                dcc.Graph(
                    id=graph_id,
                    figure=figure,
                    config={"displayModeBar": False, "responsive": True}
                )
            ]
        ),
        className="border-0 shadow-sm rounded-4 h-100"
    )


# =====================================================
# AI INSIGHT CARD
# =====================================================

def create_ai_insight_card(title, description, icon, border_color, trend=None):

    return dbc.Card(
        dbc.CardBody(
            [
                html.Div(
                    [
                        html.Div(
                            html.I(className=icon, style={"fontSize": "24px", "color": "white"}),
                            style={
                                "width": "58px",
                                "height": "58px",
                                "borderRadius": "18px",
                                "background": border_color,
                                "display": "flex",
                                "alignItems": "center",
                                "justifyContent": "center"
                            }
                        ),

                        dbc.Badge(trend, color="success", className="px-3 py-2")
                        if trend else html.Div()
                    ],
                    style={
                        "display": "flex",
                        "justifyContent": "space-between",
                        "alignItems": "center",
                        "marginBottom": "18px"
                    }
                ),

                html.H5(title, className="fw-bold mb-3"),

                html.P(
                    description,
                    style={
                        "color": "#6B7280",
                        "fontSize": "14px",
                        "lineHeight": "1.8",
                        "marginBottom": "0"
                    }
                )
            ]
        ),
        className="border-0 shadow-sm rounded-4 h-100",
        style={
            "borderTop": f"5px solid {border_color}",
            "backgroundColor": "white"
        }
    )


# =====================================================
# DASHBOARD PAGE
# =====================================================

def dashboard_page(
    selected_year=2018,
    selected_payment="all",
    revenue_range=None
):

    # =================================================
    # LOAD DATA
    # =================================================

    kpis = get_kpis()

    monthly_revenue_df = safe_dataframe(
        get_monthly_revenue(),
        {"month": ["No Data"], "revenue": [0], "year": [2018]}
    )

    payment_df = safe_dataframe(
        get_payment_analysis(),
        {"payment_type": ["No Data"], "total_revenue": [0]}
    )

    state_df = safe_dataframe(
        get_revenue_by_state(),
        {"customer_state": ["No Data"], "revenue": [0]}
    )

    top_products_df = safe_dataframe(
        get_top_products(),
        {"product_id": ["No Data"], "total_sales": [0]}
    )

    # =================================================
    # APPLY FILTERS (FIXED - NO UNPACKING)
    # =================================================

    monthly_revenue_df = apply_dashboard_filters(
        monthly_revenue_df,
        selected_year,
        selected_payment,
        revenue_range
    )

    payment_df = apply_dashboard_filters(
        payment_df,
        selected_year,
        selected_payment,
        revenue_range
    )

    state_df = apply_dashboard_filters(
        state_df,
        selected_year,
        selected_payment,
        revenue_range
    )

    top_products_df = apply_dashboard_filters(
        top_products_df,
        selected_year,
        selected_payment,
        revenue_range
    )

    # =================================================
    # KPI CALCULATIONS
    # =================================================

    total_revenue = float(monthly_revenue_df["revenue"].sum())

    total_orders = int(len(monthly_revenue_df) * 120)

    total_customers = int(state_df["customer_state"].nunique())

    average_order_value = (
        total_revenue / total_orders if total_orders > 0 else 0
    )

    # =================================================
    # CHARTS
    # =================================================

    revenue_fig = px.line(monthly_revenue_df, x="month", y="revenue", markers=True)
    revenue_fig.update_layout(**COMMON_LAYOUT, height=430)

    payment_fig = px.pie(payment_df, names="payment_type", values="total_revenue", hole=0.58)
    payment_fig.update_layout(**COMMON_LAYOUT, height=430)

    state_fig = px.bar(state_df, x="customer_state", y="revenue", text_auto=True)
    state_fig.update_layout(**COMMON_LAYOUT, height=430)

    products_fig = px.bar(top_products_df.head(10), x="product_id", y="total_sales", text_auto=True)
    products_fig.update_layout(**COMMON_LAYOUT, height=430)

    # =================================================
    # TABLE
    # =================================================

    products_table = dash_table.DataTable(
        data=top_products_df.head(10).to_dict("records"),
        columns=[
            {"name": "Product ID", "id": "product_id"},
            {"name": "Sales", "id": "total_sales"}
        ],
        page_size=10,
        style_table={"overflowX": "auto", "borderRadius": "16px"}
    )

    # =================================================
    # FINAL UI
    # =================================================

    return html.Div(
        [
            create_page_loader(),

            html.Div(
                [
                    dbc.Row(
                        [
                            dbc.Col(
                                [
                                    html.H1("Retail Analytics Dashboard",
                                            className="fw-bold",
                                            style={"fontSize": "42px", "color": "white"}),

                                    html.P(
                                        "Monitor revenue, orders, customers and business intelligence.",
                                        style={"color": "rgba(255,255,255,0.92)"}
                                    )
                                ],
                                lg=8
                            ),

                            dbc.Col(
                                dbc.Button("Export", color="light"),
                                lg=4,
                                style={"textAlign": "right"}
                            )
                        ]
                    )
                ],
                style={
                    "background": "linear-gradient(135deg, #2563EB, #7C3AED)",
                    "padding": "42px",
                    "borderRadius": "28px",
                    "marginBottom": "28px"
                }
            ),

            # KPI ROW
            dbc.Row(
                [
                    dbc.Col(create_kpi_card("Revenue", format_currency(total_revenue), "bi bi-currency-dollar")),
                    dbc.Col(create_kpi_card("Orders", format_number(total_orders), "bi bi-cart")),
                    dbc.Col(create_kpi_card("Customers", format_number(total_customers), "bi bi-people")),
                    dbc.Col(create_kpi_card("AOV", format_currency(average_order_value), "bi bi-graph-up")),
                ],
                className="g-4"
            ),

            # CHARTS
            dbc.Row(
                [
                    dbc.Col(create_chart_card("Monthly Revenue", revenue_fig, "rev"), xl=8),
                    dbc.Col(create_chart_card("Payments", payment_fig, "pay"), xl=4)
                ],
                className="g-4"
            ),

            dbc.Row(
                [
                    dbc.Col(create_chart_card("State Revenue", state_fig, "state"), xl=6),
                    dbc.Col(create_chart_card("Top Products", products_fig, "prod"), xl=6)
                ],
                className="g-4"
            ),

            # TABLE
            dbc.Card(
                dbc.CardBody(
                    [
                        html.H4("Top Products"),
                        products_table
                    ]
                ),
                className="mt-4 border-0 shadow-sm rounded-4"
            )
        ],
        style={
            "padding": "28px",
            "backgroundColor": "#F3F4F6",
            "minHeight": "100vh"
        }
    )