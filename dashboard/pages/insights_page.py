# =====================================================
# INSIGHTS PAGE
# ENTERPRISE AI ANALYTICS VERSION
# =====================================================

import pandas as pd
import plotly.express as px
import dash_bootstrap_components as dbc

from dash import html, dcc

from dashboard.components.cards import create_kpi_card
from dashboard.components.loaders import create_page_loader

from dashboard.utils.api import (
    fetch_json,
    fetch_dataframe
)

from dashboard.utils.ai_insights import generate_ai_insights

from dashboard.utils.formatting import (
    format_currency,
    format_number
)

# =====================================================
# COMMON CHART LAYOUT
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

    margin=dict(
        l=30,
        r=30,
        t=70,
        b=50
    ),

    autosize=True,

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
                    "width": "50px",
                    "height": "50px",
                    "borderRadius": "16px",
                    "background":
                    "linear-gradient(135deg, #2563EB, #7C3AED)",

                    "display": "flex",
                    "alignItems": "center",
                    "justifyContent": "center",

                    "marginRight": "18px"
                }
            ),

            html.Div(

                [

                    html.H3(
                        title,
                        className="fw-bold mb-1",
                        style={
                            "color": "#111827"
                        }
                    ),

                    html.P(
                        subtitle,
                        style={
                            "margin": "0",
                            "fontSize": "14px",
                            "color": "#6B7280"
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
# INSIGHT CARD
# =====================================================

def insight_card(insight, icon):

    return dbc.Card(

        dbc.CardBody(

            [

                html.Div(

                    [

                        html.Div(

                            html.I(
                                className=icon,
                                style={
                                    "fontSize": "20px",
                                    "color": "white"
                                }
                            ),

                            style={
                                "width": "46px",
                                "height": "46px",
                                "borderRadius": "14px",
                                "background":
                                "linear-gradient(135deg, #2563EB, #7C3AED)",

                                "display": "flex",
                                "alignItems": "center",
                                "justifyContent": "center",

                                "marginBottom": "18px"
                            }
                        ),

                        html.P(

                            insight,

                            style={
                                "fontSize": "15px",
                                "lineHeight": "1.9",
                                "color": "#374151",
                                "marginBottom": "0"
                            }
                        )

                    ]
                )

            ]
        ),

        className="border-0 shadow-sm rounded-4 h-100"
    )

# =====================================================
# PAGE
# =====================================================

def insights_page():

    try:

        # =================================================
        # DATA LOADING
        # =================================================

        kpis = fetch_json("kpis") or {}

        revenue_df = fetch_dataframe("monthly-revenue")
        products_df = fetch_dataframe("top-products")
        customers_df = fetch_dataframe("top-customers")

        # =================================================
        # SAFE FALLBACKS
        # =================================================

        if revenue_df is None or revenue_df.empty:

            revenue_df = pd.DataFrame({
                "month": ["No Data"],
                "revenue": [0]
            })

        if products_df is None or products_df.empty:

            products_df = pd.DataFrame({
                "product_id": ["No Data"],
                "total_sales": [0]
            })

        if customers_df is None or customers_df.empty:

            customers_df = pd.DataFrame({
                "customer_state": ["No Data"]
            })

        # =================================================
        # KPI VALUES
        # =================================================

        peak_revenue = revenue_df["revenue"].max()

        avg_revenue = revenue_df["revenue"].mean()

        top_product = (
            products_df
            .sort_values(
                "total_sales",
                ascending=False
            )
            ["product_id"]
            .iloc[0]
        )

        top_region = (
            customers_df["customer_state"]
            .mode()[0]
        )

        # =================================================
        # AI INSIGHTS
        # =================================================

        try:

            ai_insights = generate_ai_insights(kpis)

            if not isinstance(ai_insights, list):
                ai_insights = []

        except:

            ai_insights = []

        # =================================================
        # REVENUE CHART
        # =================================================

        revenue_fig = px.line(

            revenue_df,

            x="month",
            y="revenue",

            markers=True,

            title="Revenue Intelligence Trend"
        )

        revenue_fig.update_traces(

            line=dict(
                width=4,
                color="#2563EB"
            )
        )

        revenue_fig.update_layout(
            **COMMON_LAYOUT,
            height=430
        )

        # =================================================
        # PRODUCT CHART
        # =================================================

        product_fig = px.bar(

            products_df.head(10),

            x="product_id",
            y="total_sales",

            text_auto=True,

            title="Top Product Performance"
        )

        product_fig.update_traces(
            marker_color="#7C3AED"
        )

        product_fig.update_layout(
            **COMMON_LAYOUT,
            height=430
        )

        # =================================================
        # PAGE UI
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

                                        html.Div(

                                            html.I(
                                                className="bi bi-cpu-fill",
                                                style={
                                                    "fontSize": "42px",
                                                    "color": "white"
                                                }
                                            ),

                                            style={
                                                "width": "84px",
                                                "height": "84px",
                                                "borderRadius": "24px",
                                                "background":
                                                "rgba(255,255,255,0.12)",

                                                "display": "flex",
                                                "alignItems": "center",
                                                "justifyContent": "center",

                                                "marginBottom": "24px",

                                                "backdropFilter":
                                                "blur(10px)"
                                            }
                                        ),

                                        html.H1(

                                            "AI Strategic Intelligence",

                                            className="fw-bold text-white mb-3",

                                            style={
                                                "fontSize": "44px"
                                            }
                                        ),

                                        html.P(

                                            "Enterprise-grade retail intelligence powered by AI-driven forecasting and predictive analytics.",

                                            style={
                                                "fontSize": "17px",
                                                "lineHeight": "1.9",
                                                "color":
                                                "rgba(255,255,255,0.85)",

                                                "maxWidth": "760px"
                                            }
                                        )

                                    ],

                                    lg=8
                                ),

                                dbc.Col(

                                    [

                                        dbc.Card(

                                            dbc.CardBody(

                                                [

                                                    html.H6(
                                                        "AI STATUS",
                                                        className="text-muted"
                                                    ),

                                                    html.H3(
                                                        "ACTIVE",
                                                        className="fw-bold text-success"
                                                    ),

                                                    html.P(
                                                        "Real-time analytics engine operational.",
                                                        className="mb-0 text-muted"
                                                    )

                                                ]
                                            ),

                                            className="border-0 rounded-4 shadow-sm"
                                        )

                                    ],

                                    lg=4
                                )

                            ],

                            className="align-items-center"
                        )

                    ],

                    style={
                        "background":
                        "linear-gradient(135deg, #111827 0%, #2563EB 100%)",

                        "padding": "42px",

                        "borderRadius": "28px",

                        "marginBottom": "32px",

                        "boxShadow":
                        "0 20px 45px rgba(37,99,235,0.18)"
                    }
                ),

                # =============================================
                # KPI SECTION
                # =============================================

                section_header(
                    "Executive Metrics",
                    "Business performance overview",
                    "bi bi-speedometer2"
                ),

                dbc.Row(

                    [

                        dbc.Col(

                            create_kpi_card(
                                "Peak Revenue",
                                format_currency(peak_revenue),
                                "bi bi-graph-up-arrow",
                                "#2563EB"
                            ),

                            xl=3,
                            md=6,
                            sm=12,

                            className="mb-4"
                        ),

                        dbc.Col(

                            create_kpi_card(
                                "Average Revenue",
                                format_currency(avg_revenue),
                                "bi bi-bar-chart-fill",
                                "#10B981"
                            ),

                            xl=3,
                            md=6,
                            sm=12,

                            className="mb-4"
                        ),

                        dbc.Col(

                            create_kpi_card(
                                "Top Product",
                                top_product,
                                "bi bi-box-fill",
                                "#7C3AED"
                            ),

                            xl=3,
                            md=6,
                            sm=12,

                            className="mb-4"
                        ),

                        dbc.Col(

                            create_kpi_card(
                                "Top Region",
                                top_region,
                                "bi bi-geo-alt-fill",
                                "#F59E0B"
                            ),

                            xl=3,
                            md=6,
                            sm=12,

                            className="mb-4"
                        )

                    ],

                    className="g-4"
                ),

                # =============================================
                # ANALYTICS CHARTS
                # =============================================

                section_header(
                    "Business Analytics",
                    "Performance visualization and forecasting",
                    "bi bi-bar-chart-line-fill"
                ),

                dbc.Row(

                    [

                        dbc.Col(

                            dbc.Card(

                                dbc.CardBody(

                                    dcc.Graph(
                                        figure=revenue_fig,
                                        config={
                                            "displayModeBar": False,
                                            "responsive": True
                                        }
                                    )

                                ),

                                className="border-0 shadow-sm rounded-4 h-100"
                            ),

                            xl=7,
                            lg=12,

                            className="mb-4"
                        ),

                        dbc.Col(

                            dbc.Card(

                                dbc.CardBody(

                                    dcc.Graph(
                                        figure=product_fig,
                                        config={
                                            "displayModeBar": False,
                                            "responsive": True
                                        }
                                    )

                                ),

                                className="border-0 shadow-sm rounded-4 h-100"
                            ),

                            xl=5,
                            lg=12,

                            className="mb-4"
                        )

                    ],

                    className="g-4"
                ),

                # =============================================
                # AI INSIGHTS
                # =============================================

                section_header(
                    "AI Strategic Insights",
                    "Automated retail intelligence recommendations",
                    "bi bi-lightbulb-fill"
                ),

                dbc.Row(

                    [

                        dbc.Col(

                            insight_card(
                                insight,
                                "bi bi-stars"
                            ),

                            xl=4,
                            md=6,
                            sm=12,

                            className="mb-4"

                        )

                        for insight in (
                            ai_insights[:6]
                            if ai_insights
                            else [
                                "No AI insights available currently."
                            ]
                        )

                    ],

                    className="g-4"
                )

            ],

            className="page-container",

            style={
                "padding": "28px",
                "backgroundColor": "#F3F4F6",
                "minHeight": "100vh"
            }
        )

    except Exception as e:

        return dbc.Alert(

            [

                html.H4(
                    "Insights Page Crashed",
                    className="alert-heading"
                ),

                html.Hr(),

                html.P(str(e))

            ],

            color="danger",

            className="m-4 rounded-4"
        )