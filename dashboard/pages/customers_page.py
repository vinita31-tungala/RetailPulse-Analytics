# =====================================================
# dashboard/pages/customers_page.py
# ENTERPRISE DRILLDOWN + MODAL ANALYTICS VERSION
# STEP-2 FINAL UPDATED VERSION
# =====================================================

import pandas as pd
import plotly.express as px
import dash_bootstrap_components as dbc

from dash import html, dcc

from dashboard.components.cards import create_kpi_card
from dashboard.components.loaders import create_page_loader
from dashboard.components.tables import create_data_table
from dashboard.components.detail_modal import create_detail_modal

from dashboard.utils.formatting import (
    format_currency,
    format_number
)

from dashboard.utils.helpers import safe_divide

from dashboard.services.dashboard_service import (
    get_top_customers
)

# =====================================================
# COMMON CHART LAYOUT
# =====================================================

COMMON_LAYOUT = dict(
    template="plotly_white",

    paper_bgcolor="#FFFFFF",

    plot_bgcolor="#FFFFFF",

    font=dict(
        family="Inter, Segoe UI, sans-serif",
        size=13,
        color="#111827"
    ),

    margin=dict(
        l=20,
        r=20,
        t=60,
        b=40
    ),

    height=420
)

# =====================================================
# SAFE LOADER
# =====================================================

def load_customers():

    try:

        df = get_top_customers()

        if df is None or not isinstance(df, pd.DataFrame):
            return pd.DataFrame()

        return df.copy()

    except Exception as e:

        print(f"[CUSTOMERS LOAD ERROR] {e}")

        return pd.DataFrame()

# =====================================================
# FALLBACK
# =====================================================

def fallback_dataframe():

    return pd.DataFrame({

        "customer_id": ["NO_DATA"],

        "customer_state": ["N/A"],

        "payment_value": [0],

        "year": [2018],

        "payment_type": ["unknown"]
    })

# =====================================================
# CHART CARD
# =====================================================

def create_chart_card(title, figure, graph_id):

    return dbc.Card(

        dbc.CardBody(

            [

                html.Div(

                    [

                        html.H5(
                            title,
                            className="fw-bold mb-0"
                        ),

                        dbc.Badge(
                            "Interactive",
                            color="primary",
                            className="px-3 py-2"
                        )

                    ],

                    style={
                        "display": "flex",
                        "justifyContent": "space-between",
                        "alignItems": "center",
                        "marginBottom": "10px"
                    }
                ),

                dcc.Graph(

                    id=graph_id,

                    figure=figure,

                    config={
                        "displayModeBar": False,
                        "responsive": True
                    },

                    clear_on_unhover=True
                )

            ]
        ),

        className="border-0 shadow-sm rounded-4 h-100"
    )

# =====================================================
# DRILLDOWN PANEL
# =====================================================

def create_drilldown_panel():

    return dbc.Card(

        dbc.CardBody(

            [

                html.Div(

                    [

                        html.Div(

                            html.I(
                                className="bi bi-diagram-3-fill",
                                style={
                                    "fontSize": "24px",
                                    "color": "white"
                                }
                            ),

                            style={
                                "width": "60px",
                                "height": "60px",
                                "borderRadius": "18px",
                                "background": "linear-gradient(135deg, #2563EB, #7C3AED)",
                                "display": "flex",
                                "alignItems": "center",
                                "justifyContent": "center",
                                "marginRight": "18px"
                            }
                        ),

                        html.Div(

                            [

                                html.H4(
                                    "Customer Drilldown Analytics",
                                    className="fw-bold mb-1"
                                ),

                                html.P(
                                    "Click any chart element to inspect customer intelligence insights.",
                                    className="mb-0",
                                    style={
                                        "color": "#6B7280",
                                        "fontSize": "14px"
                                    }
                                )

                            ]
                        )

                    ],

                    style={
                        "display": "flex",
                        "alignItems": "center",
                        "marginBottom": "24px"
                    }
                ),

                dbc.Row(

                    [

                        dbc.Col(

                            dbc.Card(

                                dbc.CardBody(

                                    [

                                        html.H6(
                                            "Selected Segment",
                                            className="text-muted"
                                        ),

                                        html.H3(
                                            id="customer-drilldown-title",
                                            children="No Selection",
                                            className="fw-bold"
                                        )

                                    ]
                                ),

                                className="border-0 bg-light rounded-4"
                            ),

                            xl=4
                        ),

                        dbc.Col(

                            dbc.Card(

                                dbc.CardBody(

                                    [

                                        html.H6(
                                            "Metric Value",
                                            className="text-muted"
                                        ),

                                        html.H3(
                                            id="customer-drilldown-metric",
                                            children="$0",
                                            className="fw-bold text-primary"
                                        )

                                    ]
                                ),

                                className="border-0 bg-light rounded-4"
                            ),

                            xl=4
                        ),

                        dbc.Col(

                            dbc.Card(

                                dbc.CardBody(

                                    [

                                        html.H6(
                                            "Business Insight",
                                            className="text-muted"
                                        ),

                                        html.P(
                                            id="customer-drilldown-insight",
                                            children="Click any chart to view detailed customer analytics.",
                                            className="mb-0 fw-semibold"
                                        )

                                    ]
                                ),

                                className="border-0 bg-light rounded-4"
                            ),

                            xl=4
                        )

                    ],

                    className="g-4"
                )

            ]
        ),

        className="border-0 shadow-sm rounded-4 mb-4"
    )

# =====================================================
# PAGE
# =====================================================

def customers_page():

    # =================================================
    # LOAD DATA
    # =================================================

    customers_df = load_customers()

    if customers_df.empty:
        customers_df = fallback_dataframe()

    customers = customers_df.copy()

    # =================================================
    # COLUMN SAFETY
    # =================================================

    required_columns = [

        "customer_id",

        "customer_state",

        "payment_value"
    ]

    for col in required_columns:

        if col not in customers.columns:

            customers[col] = (
                0 if col == "payment_value"
                else "N/A"
            )

    # =================================================
    # DYNAMIC FILTER SAFETY
    # =================================================

    if "year" not in customers.columns:
        customers["year"] = 2018

    if "payment_type" not in customers.columns:
        customers["payment_type"] = "unknown"

    # =================================================
    # CLEAN DATA
    # =================================================

    customers["customer_id"] = (
        customers["customer_id"]
        .astype(str)
    )

    customers["customer_state"] = (

        customers["customer_state"]

        .astype(str)

        .str.strip()

        .str.upper()
    )

    customers["payment_type"] = (

        customers["payment_type"]

        .astype(str)

        .str.lower()
    )

    customers["payment_value"] = pd.to_numeric(

        customers["payment_value"],

        errors="coerce"

    ).fillna(0)

    customers["year"] = pd.to_numeric(

        customers["year"],

        errors="coerce"

    ).fillna(2018)

    # =================================================
    # EMPTY FILTER RESULT SAFETY
    # =================================================

    if customers.empty:

        customers = fallback_dataframe()

    # =================================================
    # STATE ANALYSIS
    # =================================================

    state_summary = (

        customers.groupby(
            "customer_state",
            dropna=False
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

        .reset_index()
    )

    state_summary["customer_state"] = (

        state_summary["customer_state"]

        .fillna("UNKNOWN")
    )

    state_summary = state_summary.sort_values(

        by="total_customers",

        ascending=False
    )

    top_states = state_summary.head(10)

    # =================================================
    # FINAL SAFETY
    # =================================================

    if top_states.empty:

        top_states = pd.DataFrame({

            "customer_state": ["NO DATA"],

            "total_customers": [0],

            "total_revenue": [0]
        })

    # =================================================
    # KPI VALUES
    # =================================================

    total_customers = int(

        customers["customer_id"]
        .nunique()
    )

    total_states = int(

        state_summary["customer_state"]
        .nunique()
    )

    total_revenue = float(

        customers["payment_value"]
        .sum()
    )

    avg_customer_value = safe_divide(
        total_revenue,
        total_customers
    )

    top_state = (
        top_states.iloc[0]["customer_state"]
        if not top_states.empty
        else "N/A"
    )

    # =================================================
    # CHARTS
    # =================================================

    state_fig = px.bar(

        top_states,

        x="customer_state",

        y="total_customers",

        text_auto=True,

        title="Top Customer States"
    )

    state_fig.update_layout(
        **COMMON_LAYOUT
    )

    state_fig.update_traces(
        marker_color="#2563EB"
    )

    # =================================================

    pie_fig = px.pie(

        top_states,

        names="customer_state",

        values="total_customers",

        hole=0.6,

        title="Customer Distribution"
    )

    pie_fig.update_layout(
        **COMMON_LAYOUT
    )

    # =================================================

    revenue_fig = px.bar(

        top_states,

        x="customer_state",

        y="total_revenue",

        text_auto=".2s",

        title="Revenue by State"
    )

    revenue_fig.update_layout(
        **COMMON_LAYOUT
    )

    revenue_fig.update_traces(
        marker_color="#7C3AED"
    )

    # =================================================
    # TABLE
    # =================================================

    table_df = customers.head(50)

    # =================================================
    # UI
    # =================================================

    return html.Div(

        [

            create_page_loader(),

            # =============================================
            # HERO
            # =============================================

            html.Div(

                [

                    dbc.Row(

                        [

                            dbc.Col(

                                [

                                    html.H1(

                                        "Customer Intelligence Dashboard",

                                        className="fw-bold text-white",

                                        style={
                                            "fontSize": "42px"
                                        }
                                    ),

                                    html.P(

                                        "Monitor customer behavior, regional performance, and revenue intelligence with interactive drilldown analytics.",

                                        style={

                                            "color": "rgba(255,255,255,0.85)",

                                            "fontSize": "17px",

                                            "lineHeight": "1.8"
                                        }
                                    )

                                ],

                                lg=8
                            ),

                            dbc.Col(

                                dbc.Button(

                                    [

                                        html.I(
                                            className="bi bi-download me-2"
                                        ),

                                        "Export"
                                    ],

                                    color="light",

                                    className="fw-bold rounded-4"
                                ),

                                lg=4,

                                style={
                                    "display": "flex",
                                    "justifyContent": "flex-end"
                                }
                            )

                        ],

                        className="g-3 align-items-center"
                    )

                ],

                style={
                    "padding": "40px",
                    "borderRadius": "28px",
                    "background": "linear-gradient(135deg, #2563EB, #7C3AED)",
                    "marginBottom": "28px"
                }
            ),

            # =============================================
            # DRILLDOWN PANEL
            # =============================================

            create_drilldown_panel(),

            # =============================================
            # KPI ROW
            # =============================================

            dbc.Row(

                [

                    dbc.Col(

                        create_kpi_card(

                            "Total Customers",

                            format_number(total_customers),

                            "bi bi-people-fill",

                            "#2563EB"
                        ),

                        xl=3
                    ),

                    dbc.Col(

                        create_kpi_card(

                            "States",

                            format_number(total_states),

                            "bi bi-geo-alt-fill",

                            "#7C3AED"
                        ),

                        xl=3
                    ),

                    dbc.Col(

                        create_kpi_card(

                            "Top State",

                            top_state,

                            "bi bi-bar-chart-fill",

                            "#10B981"
                        ),

                        xl=3
                    ),

                    dbc.Col(

                        create_kpi_card(

                            "Avg Value",

                            format_currency(avg_customer_value),

                            "bi bi-currency-dollar",

                            "#F59E0B"
                        ),

                        xl=3
                    )

                ],

                className="g-4"
            ),

            # =============================================
            # CHARTS
            # =============================================

            dbc.Row(

                [

                    dbc.Col(

                        create_chart_card(
                            "Top Customer States",
                            state_fig,
                            "customers-state-chart"
                        ),

                        xl=8
                    ),

                    dbc.Col(

                        create_chart_card(
                            "Customer Distribution",
                            pie_fig,
                            "customers-distribution-chart"
                        ),

                        xl=4
                    )

                ],

                className="g-4"
            ),

            dbc.Row(

                [

                    dbc.Col(

                        create_chart_card(
                            "Revenue by State",
                            revenue_fig,
                            "customers-revenue-chart"
                        ),

                        width=12
                    )

                ],

                className="g-4"
            ),

            # =============================================
            # TABLE
            # =============================================

            dbc.Card(

                dbc.CardBody(

                    [

                        html.Div(

                            [

                                html.H4(
                                    "Customer Analytics Table"
                                ),

                                dbc.Button(
                                    "Export",
                                    color="primary"
                                )

                            ],

                            style={
                                "display": "flex",
                                "justifyContent": "space-between"
                            }
                        ),

                        create_data_table(
                            "customers-table",
                            table_df
                        )

                    ]
                ),

                className="border-0 shadow-sm rounded-4"
            )

        ],

        style={
            "padding": "28px",
            "backgroundColor": "#F3F4F6",
            "minHeight": "100vh"
        }
    )