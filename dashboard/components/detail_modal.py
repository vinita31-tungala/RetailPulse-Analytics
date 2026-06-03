# =====================================================
# dashboard/components/detail_modal.py
# ENTERPRISE DRILLDOWN DETAIL MODAL
# STEP-2 FINAL PROFESSIONAL VERSION
# =====================================================

import dash_bootstrap_components as dbc

from dash import (
    html,
    dash_table
)

# =====================================================
# DRILLDOWN DATA TABLE
# =====================================================

def create_detail_table():

    return dash_table.DataTable(

        id="drilldown-table",

        columns=[],
        data=[],

        page_size=12,

        sort_action="native",
        filter_action="native",

        export_format="csv",

        style_table={
            "overflowX": "auto",
            "borderRadius": "18px",
            "border": "1px solid #E5E7EB"
        },

        style_header={
            "backgroundColor": "#111827",
            "color": "white",
            "fontWeight": "700",
            "fontSize": "14px",
            "padding": "14px",
            "border": "none"
        },

        style_cell={

            "padding": "14px",

            "fontSize": "13px",

            "fontFamily": "Inter, Segoe UI, sans-serif",

            "border": "1px solid #F3F4F6",

            "textAlign": "left",

            "backgroundColor": "white",

            "color": "#374151",

            "minWidth": "140px",
            "maxWidth": "300px",

            "whiteSpace": "normal",

            "height": "auto"
        },

        style_data_conditional=[

            {
                "if": {"row_index": "odd"},
                "backgroundColor": "#F9FAFB"
            },

            {
                "if": {"state": "selected"},
                "backgroundColor": "#DBEAFE",
                "border": "1px solid #2563EB"
            },

            {
                "if": {"state": "active"},
                "border": "1px solid #2563EB"
            }
        ]
    )

# =====================================================
# KPI SUMMARY CARD
# =====================================================

def create_summary_card(title, value_id, icon, color):

    return dbc.Card(

        dbc.CardBody(

            [

                html.Div(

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
                                "background": color,
                                "display": "flex",
                                "alignItems": "center",
                                "justifyContent": "center",
                                "marginRight": "16px"
                            }
                        ),

                        html.Div(

                            [

                                html.P(
                                    title,
                                    className="text-muted mb-1",
                                    style={
                                        "fontSize": "13px",
                                        "fontWeight": "600"
                                    }
                                ),

                                html.H4(
                                    id=value_id,
                                    children="-",
                                    className="fw-bold mb-0",
                                    style={
                                        "color": "#111827"
                                    }
                                )

                            ]
                        )

                    ],

                    style={
                        "display": "flex",
                        "alignItems": "center"
                    }
                )

            ]
        ),

        className="border-0 shadow-sm rounded-4 h-100"
    )

# =====================================================
# FACTORY FUNCTION
# IMPORTANT:
# RETURN FRESH MODAL INSTANCE
# =====================================================

def create_detail_modal():

    return dbc.Modal(

        [

            # =================================================
            # HEADER
            # =================================================

            dbc.ModalHeader(

                [

                    html.Div(

                        [

                            html.Div(

                                html.I(
                                    className="bi bi-bar-chart-line-fill",
                                    style={
                                        "fontSize": "28px",
                                        "color": "white"
                                    }
                                ),

                                style={
                                    "width": "64px",
                                    "height": "64px",
                                    "borderRadius": "20px",
                                    "background": "linear-gradient(135deg, #2563EB, #7C3AED)",
                                    "display": "flex",
                                    "alignItems": "center",
                                    "justifyContent": "center",
                                    "marginRight": "18px"
                                }
                            ),

                            html.Div(

                                [

                                    html.H3(

                                        id="drilldown-modal-title",

                                        children="Analytics Drilldown",

                                        className="fw-bold mb-1",

                                        style={
                                            "color": "#111827"
                                        }
                                    ),

                                    html.P(

                                        id="drilldown-modal-subtitle",

                                        children="Detailed analytics intelligence records",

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
                            "alignItems": "center"
                        }
                    )

                ],

                close_button=True
            ),

            # =================================================
            # BODY
            # =================================================

            dbc.ModalBody(

                [

                    # =============================================
                    # SUMMARY KPIs
                    # =============================================

                    dbc.Row(

                        [

                            dbc.Col(

                                create_summary_card(
                                    "Selected Segment",
                                    "drilldown-selected-value",
                                    "bi bi-diagram-3-fill",
                                    "linear-gradient(135deg, #2563EB, #3B82F6)"
                                ),

                                xl=4
                            ),

                            dbc.Col(

                                create_summary_card(
                                    "Total Records",
                                    "drilldown-total-records",
                                    "bi bi-table",
                                    "linear-gradient(135deg, #7C3AED, #8B5CF6)"
                                ),

                                xl=4
                            ),

                            dbc.Col(

                                create_summary_card(
                                    "Revenue Impact",
                                    "drilldown-total-revenue",
                                    "bi bi-currency-dollar",
                                    "linear-gradient(135deg, #10B981, #34D399)"
                                ),

                                xl=4
                            )

                        ],

                        className="g-4 mb-4"
                    ),

                    # =============================================
                    # INSIGHT PANEL
                    # =============================================

                    dbc.Alert(

                        [

                            html.Div(

                                [

                                    html.I(
                                        className="bi bi-lightbulb-fill me-3",
                                        style={
                                            "fontSize": "20px"
                                        }
                                    ),

                                    html.Div(

                                        [

                                            html.H6(
                                                "Business Insight",
                                                className="fw-bold mb-1"
                                            ),

                                            html.Div(
                                                id="drilldown-insight-text",
                                                children="Interactive drilldown insights will appear here."
                                            )

                                        ]
                                    )

                                ],

                                style={
                                    "display": "flex",
                                    "alignItems": "flex-start"
                                }
                            )

                        ],

                        color="primary",

                        className="border-0 rounded-4 mb-4"
                    ),

                    # =============================================
                    # TABLE SECTION
                    # =============================================

                    dbc.Card(

                        dbc.CardBody(

                            [

                                html.Div(

                                    [

                                        html.Div(

                                            [

                                                html.H4(
                                                    "Detailed Analytics Records",
                                                    className="fw-bold mb-1"
                                                ),

                                                html.P(
                                                    "Filtered drilldown dataset with real-time analytics.",
                                                    className="text-muted mb-0"
                                                )

                                            ]
                                        ),

                                        html.Div(

                                            [

                                                dbc.Button(

                                                    [

                                                        html.I(
                                                            className="bi bi-download me-2"
                                                        ),

                                                        "Export CSV"

                                                    ],

                                                    id="drilldown-export-btn",

                                                    color="primary",

                                                    className="rounded-3 fw-semibold me-2"
                                                ),

                                                dbc.Button(

                                                    [

                                                        html.I(
                                                            className="bi bi-arrow-clockwise me-2"
                                                        ),

                                                        "Refresh"

                                                    ],

                                                    id="drilldown-refresh-btn",

                                                    color="light",

                                                    className="rounded-3 fw-semibold"
                                                )

                                            ]
                                        )

                                    ],

                                    style={
                                        "display": "flex",
                                        "justifyContent": "space-between",
                                        "alignItems": "center",
                                        "marginBottom": "20px",
                                        "flexWrap": "wrap",
                                        "gap": "14px"
                                    }
                                ),

                                create_detail_table()

                            ]
                        ),

                        className="border-0 shadow-sm rounded-4"
                    )

                ]
            ),

            # =================================================
            # FOOTER
            # =================================================

            dbc.ModalFooter(

                [

                    html.Div(

                        [

                            html.Div(

                                [

                                    html.I(
                                        className="bi bi-shield-check me-2"
                                    ),

                                    html.Span(
                                        "Enterprise Drilldown Analytics Enabled",
                                        className="fw-semibold"
                                    )

                                ],

                                style={
                                    "display": "flex",
                                    "alignItems": "center",
                                    "color": "#10B981"
                                }
                            ),

                            dbc.Button(

                                [

                                    html.I(
                                        className="bi bi-x-circle me-2"
                                    ),

                                    "Close"

                                ],

                                id="close-drilldown-modal",

                                color="secondary",

                                className="rounded-3 px-4 fw-semibold"
                            )

                        ],

                        style={
                            "display": "flex",
                            "justifyContent": "space-between",
                            "alignItems": "center",
                            "width": "100%"
                        }
                    )

                ]
            )

        ],

        id="drilldown-modal",

        is_open=False,

        size="xl",

        centered=True,

        scrollable=True,

        backdrop=True,

        keyboard=True,

        fade=True
    )