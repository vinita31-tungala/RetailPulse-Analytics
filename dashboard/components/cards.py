# =====================================================
# ENTERPRISE KPI CARD COMPONENT
# =====================================================

import dash_bootstrap_components as dbc

from dash import html


# =====================================================
# KPI CARD
# =====================================================

def create_kpi_card(

    title,

    value,

    icon,

    color="#2563EB",

    trend="+12.5%",

    trend_positive=True
):

    title = title if title is not None else "N/A"
    value = value if value is not None else "0"
    icon = icon if icon else "bi bi-bar-chart-fill"

    trend_icon = (
        "bi bi-arrow-up-right"
        if trend_positive
        else "bi bi-arrow-down-right"
    )

    trend_color = (
        "#16A34A"
        if trend_positive
        else "#DC2626"
    )

    return dbc.Card(

        dbc.CardBody(

            [

                # =====================================
                # HEADER
                # =====================================

                html.Div(

                    [

                        html.Div(

                            html.I(
                                className=icon,
                                style={
                                    "fontSize": "28px",
                                    "color": "white"
                                }
                            ),

                            className="kpi-icon",

                            style={
                                "background": color
                            }
                        ),

                        dbc.Badge(

                            [

                                html.I(
                                    className=trend_icon,
                                    style={
                                        "marginRight": "6px"
                                    }
                                ),

                                trend

                            ],

                            style={
                                "background": "#ECFDF5",
                                "color": trend_color,
                                "fontWeight": "700",
                                "padding": "8px 12px",
                                "borderRadius": "12px"
                            }
                        )

                    ],

                    style={
                        "display": "flex",
                        "justifyContent": "space-between",
                        "alignItems": "center"
                    }
                ),

                # =====================================
                # TITLE
                # =====================================

                html.Div(

                    title,

                    className="kpi-title",

                    style={
                        "marginTop": "18px"
                    }
                ),

                # =====================================
                # VALUE
                # =====================================

                html.H2(

                    value,

                    className="kpi-value"
                ),

                # =====================================
                # FOOTER
                # =====================================

                html.Div(

                    [

                        html.I(
                            className="bi bi-activity",
                            style={
                                "marginRight": "8px"
                            }
                        ),

                        "Updated in real time"

                    ],

                    style={
                        "fontSize": "13px",
                        "color": "#64748B",
                        "marginTop": "12px"
                    }
                )

            ]

        ),

        className="kpi-card shadow-sm border-0"
    )