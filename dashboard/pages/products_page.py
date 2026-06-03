# =====================================================
# dashboard/pages/products_page.py
# ENTERPRISE PRODUCTS ANALYTICS PAGE
# STEP-2 FINAL DRILLDOWN VERSION
# DUPLICATE MODAL FIXED VERSION
# =====================================================

import pandas as pd
import plotly.express as px
import dash_bootstrap_components as dbc

from dash import html, dcc

from dashboard.components.cards import create_kpi_card
from dashboard.components.filters import create_filters
from dashboard.components.loaders import create_page_loader

from dashboard.utils.formatting import (
    format_currency,
    format_number
)

from dashboard.utils.filter_helpers import (
    apply_dashboard_filters
)

# =====================================================
# SERVICE LAYER
# =====================================================

from dashboard.services.dashboard_service import (
    get_top_products
)

# =====================================================
# SAFE DATAFRAME
# =====================================================

def safe_dataframe(data, fallback):

    if data is None or not isinstance(data, pd.DataFrame) or data.empty:
        return pd.DataFrame(fallback)

    return data.copy()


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
    margin=dict(l=24, r=24, t=70, b=50),
    height=420,
    hovermode="x unified"
)

# =====================================================
# SECTION HEADER
# =====================================================

def section_header(title, subtitle, icon):

    return html.Div(
        [
            html.Div(
                html.I(
                    className=icon,
                    style={
                        "fontSize": "22px",
                        "color": "white"
                    }
                ),
                style={
                    "width": "52px",
                    "height": "52px",
                    "borderRadius": "16px",
                    "background": "linear-gradient(135deg, #2563EB, #7C3AED)",
                    "display": "flex",
                    "alignItems": "center",
                    "justifyContent": "center",
                    "marginRight": "16px"
                }
            ),

            html.Div(
                [
                    html.H3(title, className="fw-bold mb-1"),

                    html.P(
                        subtitle,
                        style={
                            "color": "#6B7280",
                            "margin": 0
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
    )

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
                                className="bi bi-boxes",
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
                                    "Product Drilldown Analytics",
                                    className="fw-bold mb-1"
                                ),

                                html.P(
                                    "Click charts to inspect detailed product intelligence and revenue analytics.",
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
                                            "Selected Product",
                                            className="text-muted"
                                        ),

                                        html.H3(
                                            id="product-drilldown-title",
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
                                            "Sales Value",
                                            className="text-muted"
                                        ),

                                        html.H3(
                                            id="product-drilldown-metric",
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
                                            id="product-drilldown-insight",
                                            children="Click any product chart segment to inspect detailed analytics.",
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
# HEADER
# =====================================================

def page_header():

    return html.Div(

        dbc.Row(

            [

                dbc.Col(

                    [

                        html.Div(

                            [

                                html.Div(

                                    html.I(
                                        className="bi bi-box-seam-fill",
                                        style={
                                            "fontSize": "42px",
                                            "color": "white"
                                        }
                                    ),

                                    style={
                                        "width": "78px",
                                        "height": "78px",
                                        "borderRadius": "22px",
                                        "background": "rgba(255,255,255,0.18)",
                                        "display": "flex",
                                        "alignItems": "center",
                                        "justifyContent": "center",
                                        "marginRight": "20px"
                                    }
                                ),

                                html.Div(

                                    [

                                        html.H1(
                                            "Products Intelligence Hub",
                                            className="fw-bold text-white mb-2",
                                            style={
                                                "fontSize": "clamp(28px, 4vw, 42px)"
                                            }
                                        ),

                                        html.P(
                                            "Track product performance, revenue contribution, and inventory intelligence with drilldown analytics.",
                                            className="text-light mb-0"
                                        )

                                    ]
                                )

                            ],

                            style={
                                "display": "flex",
                                "alignItems": "center",
                                "flexWrap": "wrap"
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
        ),

        style={
            "background": "linear-gradient(135deg, #2563EB, #7C3AED)",
            "padding": "40px",
            "borderRadius": "28px",
            "marginBottom": "30px"
        }
    )

# =====================================================
# PAGE
# =====================================================

def products_page():

    # =================================================
    # LOAD DATA
    # =================================================

    df = get_top_products()

    products_df = safe_dataframe(
        df,
        {
            "product_id": ["No Data"],
            "total_sales": [0]
        }
    )

    # =================================================
    # COLUMN SAFETY
    # =================================================

    if "product_id" not in products_df.columns:
        products_df["product_id"] = "Unknown"

    if "total_sales" not in products_df.columns:
        products_df["total_sales"] = 0

    if "order_year" not in products_df.columns:
        products_df["order_year"] = 2018

    if "payment_type" not in products_df.columns:
        products_df["payment_type"] = "unknown"

    # =================================================
    # CLEAN DATA
    # =================================================

    products_df["product_id"] = (
        products_df["product_id"]
        .astype(str)
    )

    products_df["payment_type"] = (
        products_df["payment_type"]
        .astype(str)
        .str.lower()
        .str.strip()
    )

    products_df["order_year"] = pd.to_numeric(
        products_df["order_year"],
        errors="coerce"
    ).fillna(2018)

    products_df["total_sales"] = pd.to_numeric(
        products_df["total_sales"],
        errors="coerce"
    ).fillna(0)

    products_df["short_product_id"] = (
        products_df["product_id"]
        .str[:14]
    )

    # =================================================
    # APPLY FILTERS
    # =================================================

    filtered_df = apply_dashboard_filters(products_df)

    if filtered_df.empty:

        filtered_df = pd.DataFrame({

            "product_id": ["No Data"],

            "short_product_id": ["No Data"],

            "total_sales": [0]
        })

    # =================================================
    # KPI CALCULATION
    # =================================================

    total_products = int(
        filtered_df["product_id"].nunique()
    )

    total_sales = float(
        filtered_df["total_sales"].sum()
    )

    avg_sales = (
        total_sales / total_products
        if total_products > 0 else 0
    )

    top_product = (

        filtered_df.sort_values(
            "total_sales",
            ascending=False
        )["short_product_id"].iloc[0]

        if not filtered_df.empty
        else "N/A"
    )

    # =================================================
    # CHARTS
    # =================================================

    products_fig = px.bar(

        filtered_df.head(10),

        x="short_product_id",

        y="total_sales",

        text_auto=".2s",

        title="Top Selling Products"
    )

    products_fig.update_layout(
        **COMMON_LAYOUT
    )

    products_fig.update_traces(
        marker_color="#2563EB"
    )

    pie_fig = px.pie(

        filtered_df.head(5),

        names="short_product_id",

        values="total_sales",

        hole=0.58,

        title="Revenue Contribution"
    )

    pie_fig.update_layout(
        **COMMON_LAYOUT
    )

    distribution_fig = px.histogram(

        filtered_df,

        x="total_sales",

        nbins=20,

        title="Sales Distribution"
    )

    distribution_fig.update_layout(
        **COMMON_LAYOUT
    )

    distribution_fig.update_traces(
        marker_color="#7C3AED"
    )

    drilldown_fig = px.bar(

        filtered_df.head(10),

        x="short_product_id",

        y="total_sales",

        text_auto=".2s",

        title="Interactive Product Drilldown Analytics"
    )

    drilldown_fig.update_layout(
        **COMMON_LAYOUT
    )

    drilldown_fig.update_traces(
        marker_color="#10B981"
    )

    # =================================================
    # TABLE
    # =================================================

    table_df = (
        filtered_df
        .sort_values(
            "total_sales",
            ascending=False
        )
        .head(15)
    )

    # =================================================
    # UI
    # =================================================

    return html.Div(

        [

            create_page_loader(),

            # HERO
            page_header(),

            # =================================================
            # FILTERS
            # =================================================

            html.Div(
                create_filters(),
                className="mb-4"
            ),

            # =================================================
            # DRILLDOWN PANEL
            # =================================================

            create_drilldown_panel(),

            # =================================================
            # SECTION HEADER
            # =================================================

            section_header(
                "Products Performance",
                "Enterprise product intelligence metrics",
                "bi bi-grid-1x2-fill"
            ),

            # =================================================
            # KPI ROW
            # =================================================

            dbc.Row(

                [

                    dbc.Col(

                        create_kpi_card(
                            "Total Products",
                            format_number(total_products),
                            "bi bi-box-fill",
                            "#2563EB"
                        ),

                        xl=3
                    ),

                    dbc.Col(

                        create_kpi_card(
                            "Total Sales",
                            format_currency(total_sales),
                            "bi bi-currency-dollar",
                            "#10B981"
                        ),

                        xl=3
                    ),

                    dbc.Col(

                        create_kpi_card(
                            "Average Sales",
                            format_currency(avg_sales),
                            "bi bi-graph-up-arrow",
                            "#F59E0B"
                        ),

                        xl=3
                    ),

                    dbc.Col(

                        create_kpi_card(
                            "Best Seller",
                            top_product,
                            "bi bi-star-fill",
                            "#7C3AED"
                        ),

                        xl=3
                    )

                ],

                className="g-4"
            ),

            # =================================================
            # ANALYTICS HEADER
            # =================================================

            section_header(
                "Product Analytics",
                "Interactive drilldown product intelligence",
                "bi bi-bar-chart-line-fill"
            ),

            # =================================================
            # MAIN CHARTS
            # =================================================

            dbc.Row(

                [

                    dbc.Col(
                        create_chart_card(
                            "Top Selling Products",
                            products_fig,
                            "products-sales-chart"
                        ),
                        xl=8
                    ),

                    dbc.Col(
                        create_chart_card(
                            "Revenue Contribution",
                            pie_fig,
                            "products-pie-chart"
                        ),
                        xl=4
                    )

                ],

                className="g-4"
            ),

            # =================================================
            # DRILLDOWN ANALYTICS
            # =================================================

            dbc.Row(

                [

                    dbc.Col(

                        create_chart_card(
                            "Drilldown Product Analytics",
                            drilldown_fig,
                            "products-drilldown-chart"
                        ),

                        width=12
                    )

                ],

                className="g-4"
            ),

            # =================================================
            # DISTRIBUTION CHART
            # =================================================

            dbc.Card(

                dbc.CardBody(

                    dcc.Graph(
                        id="products-distribution-chart",
                        figure=distribution_fig,
                        config={
                            "displayModeBar": False
                        },
                        clear_on_unhover=True
                    )

                ),

                className="border-0 shadow-sm rounded-4 mb-4"
            ),

            # =================================================
            # TABLE HEADER
            # =================================================

            section_header(
                "Products Table",
                "Detailed product sales performance",
                "bi bi-table"
            ),

            # =================================================
            # TABLE
            # =================================================

            dbc.Card(

                dbc.CardBody(

                    dbc.Table.from_dataframe(

                        table_df,

                        striped=True,
                        bordered=False,
                        hover=True,
                        responsive=True
                    )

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