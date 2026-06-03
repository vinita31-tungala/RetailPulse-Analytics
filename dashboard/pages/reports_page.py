# =====================================================
# dashboard/pages/reports_page.py
# FINAL PROFESSIONAL RESPONSIVE VERSION
# =====================================================

import pandas as pd
import dash_bootstrap_components as dbc

from dash import html

from dashboard.components.cards import create_kpi_card
from dashboard.components.loaders import create_page_loader
from dashboard.utils.formatting import format_number


# =====================================================
# SAFE DATA LOADER
# =====================================================

def load_reports():

    try:

        df = pd.DataFrame({

            "Report Name": [
                "Sales Performance Report",
                "Customer Intelligence Report",
                "Inventory Forecast Report",
                "Regional Revenue Report",
                "Operational Efficiency Report"
            ],

            "Generated On": [
                "2026-05-12 10:45 AM",
                "2026-05-11 04:10 PM",
                "2026-05-10 02:35 PM",
                "2026-05-09 11:20 AM",
                "2026-05-08 09:15 AM"
            ],

            "Department": [
                "Sales",
                "Customers",
                "Inventory",
                "Operations",
                "Management"
            ],

            "Status": [
                "Completed",
                "Completed",
                "Completed",
                "Pending",
                "Completed"
            ]
        })

        return df

    except Exception:

        return pd.DataFrame()


# =====================================================
# STATUS BADGE
# =====================================================

def status_badge(status):

    color_map = {

        "Completed": "success",
        "Pending": "warning",
        "Failed": "danger"

    }

    return dbc.Badge(

        status,

        color=color_map.get(status, "secondary"),

        className="px-3 py-2 rounded-pill fw-semibold"
    )


# =====================================================
# HERO SECTION
# =====================================================

def page_header():

    return html.Div(

        [

            dbc.Row(

                [

                    dbc.Col(

                        [

                            html.Div(

                                [

                                    html.Div(

                                        html.I(

                                            className="bi bi-file-earmark-bar-graph-fill",

                                            style={
                                                "fontSize": "42px",
                                                "color": "white"
                                            }
                                        ),

                                        style={

                                            "width": "78px",
                                            "height": "78px",

                                            "borderRadius": "22px",

                                            "background": "rgba(255,255,255,0.15)",

                                            "display": "flex",
                                            "alignItems": "center",
                                            "justifyContent": "center",

                                            "marginRight": "20px"
                                        }
                                    ),

                                    html.Div(

                                        [

                                            html.H1(

                                                "Reports Intelligence Center",

                                                className="fw-bold text-white mb-2",

                                                style={
                                                    "fontSize": "clamp(28px, 4vw, 42px)"
                                                }
                                            ),

                                            html.P(

                                                "Generate, monitor and export advanced business reports with real-time analytics.",

                                                className="text-light mb-0",

                                                style={
                                                    "fontSize": "16px",
                                                    "opacity": "0.92",
                                                    "lineHeight": "1.7"
                                                }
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

                        lg=8,
                        md=12
                    ),

                    dbc.Col(

                        [

                            dbc.Button(

                                [

                                    html.I(
                                        className="bi bi-download me-2"
                                    ),

                                    "Export Reports"

                                ],

                                color="light",

                                style={
                                    "borderRadius": "14px",
                                    "padding": "12px 22px",
                                    "fontWeight": "700"
                                }
                            )

                        ],

                        lg=4,
                        md=12,

                        style={
                            "display": "flex",
                            "justifyContent": "flex-end",
                            "alignItems": "center"
                        }
                    )

                ],

                className="g-3 align-items-center"
            )

        ],

        style={

            "background": "linear-gradient(135deg, #111827, #2563EB)",

            "padding": "40px",

            "borderRadius": "28px",

            "marginBottom": "28px",

            "boxShadow": "0 15px 40px rgba(17,24,39,0.18)"
        }
    )


# =====================================================
# REPORT TABLE
# =====================================================

def build_reports_table(df):

    table_header = html.Thead(

        html.Tr(

            [

                html.Th("Report Name"),
                html.Th("Generated On"),
                html.Th("Department"),
                html.Th("Status")

            ]
        )
    )

    table_body = html.Tbody(

        [

            html.Tr(

                [

                    html.Td(df.iloc[i]["Report Name"]),

                    html.Td(df.iloc[i]["Generated On"]),

                    html.Td(df.iloc[i]["Department"]),

                    html.Td(
                        status_badge(
                            df.iloc[i]["Status"]
                        )
                    )

                ]

            )

            for i in range(len(df))

        ]
    )

    return dbc.Table(

        [table_header, table_body],

        striped=True,

        bordered=False,

        hover=True,

        responsive=True,

        className="align-middle"
    )


# =====================================================
# PAGE
# =====================================================

def reports_page():

    try:

        # =================================================
        # LOAD DATA
        # =================================================

        report_history_df = load_reports()

        # =================================================
        # FALLBACK
        # =================================================

        if report_history_df.empty:

            report_history_df = pd.DataFrame({

                "Report Name": ["No Reports Available"],

                "Generated On": ["-"],

                "Department": ["-"],

                "Status": ["Pending"]

            })

        # =================================================
        # KPI VALUES
        # =================================================

        total_reports = len(report_history_df)

        completed_reports = len(

            report_history_df[
                report_history_df["Status"] == "Completed"
            ]
        )

        pending_reports = len(

            report_history_df[
                report_history_df["Status"] == "Pending"
            ]
        )

        departments = report_history_df[
            "Department"
        ].nunique()

        # =================================================
        # TABLE
        # =================================================

        reports_table = build_reports_table(
            report_history_df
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

                page_header(),

                # =============================================
                # KPI ROW
                # =============================================

                dbc.Row(

                    [

                        dbc.Col(

                            create_kpi_card(
                                "Total Reports",
                                format_number(total_reports),
                                "bi bi-file-earmark-text-fill",
                                "#2563EB"
                            ),

                            xl=3,
                            lg=6,
                            md=6,
                            sm=12,

                            className="mb-4"
                        ),

                        dbc.Col(

                            create_kpi_card(
                                "Completed",
                                format_number(completed_reports),
                                "bi bi-check-circle-fill",
                                "#10B981"
                            ),

                            xl=3,
                            lg=6,
                            md=6,
                            sm=12,

                            className="mb-4"
                        ),

                        dbc.Col(

                            create_kpi_card(
                                "Pending",
                                format_number(pending_reports),
                                "bi bi-clock-fill",
                                "#F59E0B"
                            ),

                            xl=3,
                            lg=6,
                            md=6,
                            sm=12,

                            className="mb-4"
                        ),

                        dbc.Col(

                            create_kpi_card(
                                "Departments",
                                format_number(departments),
                                "bi bi-building-fill",
                                "#7C3AED"
                            ),

                            xl=3,
                            lg=6,
                            md=6,
                            sm=12,

                            className="mb-4"
                        )

                    ],

                    className="g-4"
                ),

                # =============================================
                # REPORTS TABLE
                # =============================================

                dbc.Card(

                    dbc.CardBody(

                        [

                            html.Div(

                                [

                                    html.Div(

                                        [

                                            html.H4(
                                                "Recent Reports",
                                                className="fw-bold mb-1"
                                            ),

                                            html.P(
                                                "Latest generated business intelligence reports",
                                                className="text-muted mb-0"
                                            )

                                        ]
                                    ),

                                    dbc.Button(

                                        [

                                            html.I(
                                                className="bi bi-download me-2"
                                            ),

                                            "Export"

                                        ],

                                        color="primary",

                                        style={
                                            "borderRadius": "12px",
                                            "fontWeight": "600"
                                        }
                                    )

                                ],

                                style={

                                    "display": "flex",

                                    "justifyContent": "space-between",

                                    "alignItems": "center",

                                    "marginBottom": "24px",

                                    "flexWrap": "wrap",

                                    "gap": "12px"
                                }
                            ),

                            reports_table

                        ]
                    ),

                    className="border-0 shadow-sm rounded-4"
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
                    "Reports Page Crashed"
                ),

                html.Hr(),

                html.P(str(e))

            ],

            color="danger",

            className="m-4 rounded-4"
        )