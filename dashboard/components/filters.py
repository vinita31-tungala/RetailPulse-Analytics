# =====================================================
# dashboard/components/filters.py
# ENTERPRISE DYNAMIC FILTER SYSTEM (STEP-1 UPDATED)
# =====================================================

from dash import html, dcc
import dash_bootstrap_components as dbc


# =====================================================
# DROPDOWN STYLE
# =====================================================

DROPDOWN_STYLE = {
    "fontSize": "14px",
    "color": "#111827"
}


# =====================================================
# FILTER LABEL
# =====================================================

def filter_label(title):

    return html.Label(

        title,

        className="fw-bold mb-2",

        style={
            "color": "#111827",
            "fontSize": "14px"
        }
    )


# =====================================================
# REUSABLE DROPDOWN
# =====================================================

def create_filter_dropdown(
    component_id,
    title,
    options,
    value=None,
    multi=False,
    placeholder="Select Option"
):

    return html.Div(

        [

            filter_label(title),

            dcc.Dropdown(

                id=component_id,

                options=options,

                value=value,

                multi=multi,

                clearable=True,

                searchable=True,

                placeholder=placeholder,

                className="dashboard-dropdown",

                style=DROPDOWN_STYLE
            )

        ]
    )


# =====================================================
# FILTER HEADER
# =====================================================

def create_filter_header():

    return html.Div(

        [

            html.Div(

                html.I(

                    className="bi bi-funnel-fill",

                    style={
                        "fontSize": "20px",
                        "color": "white"
                    }
                ),

                style={

                    "width": "48px",
                    "height": "48px",

                    "borderRadius": "14px",

                    "background":
                    "linear-gradient(135deg, #2563EB, #7C3AED)",

                    "display": "flex",
                    "alignItems": "center",
                    "justifyContent": "center",

                    "marginRight": "16px",

                    "flexShrink": "0"
                }
            ),

            html.Div(

                [

                    html.H4(

                        "Dynamic Analytics Filters",

                        className="fw-bold mb-1",

                        style={
                            "fontSize": "24px",
                            "color": "#111827"
                        }
                    ),

                    html.P(

                        "Real-time filtering for KPIs, charts, tables and operational analytics.",

                        className="mb-0",

                        style={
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
            "marginBottom": "28px",
            "flexWrap": "wrap"
        }
    )


# =====================================================
# FILTER STATUS BAR
# =====================================================

def create_status_bar():

    return html.Div(

        [

            html.Div(

                [

                    html.I(

                        className="bi bi-lightning-charge-fill",

                        style={
                            "marginRight": "10px",
                            "color": "#2563EB"
                        }
                    ),

                    html.Span(

                        "Dashboard updates automatically when filters change.",

                        style={
                            "fontSize": "14px",
                            "fontWeight": "500",
                            "color": "#374151"
                        }
                    )

                ],

                style={
                    "display": "flex",
                    "alignItems": "center",
                    "flexWrap": "wrap"
                }
            )

        ],

        style={

            "marginTop": "28px",

            "padding": "14px 18px",

            "backgroundColor": "#F8FAFC",

            "border": "1px solid #E2E8F0",

            "borderRadius": "14px"
        }
    )


# =====================================================
# MAIN FILTER COMPONENT
# =====================================================

def create_filters():

    return dbc.Card(

        dbc.CardBody(

            [

                # =============================================
                # HEADER
                # =============================================

                create_filter_header(),

                # =============================================
                # FILTER ROW
                # =============================================

                dbc.Row(

                    [

                        # =====================================
                        # YEAR FILTER
                        # =====================================

                        dbc.Col(

                            create_filter_dropdown(

                                component_id="year-filter",

                                title="Select Year",

                                options=[

                                    {
                                        "label": "2016",
                                        "value": 2016
                                    },

                                    {
                                        "label": "2017",
                                        "value": 2017
                                    },

                                    {
                                        "label": "2018",
                                        "value": 2018
                                    }

                                ],

                                value=[2018],

                                multi=True,

                                placeholder="Choose Year"

                            ),

                            xl=3,
                            lg=6,
                            md=12,
                            sm=12,

                            className="mb-3"
                        ),

                        # =====================================
                        # STATE FILTER
                        # =====================================

                        dbc.Col(

                            create_filter_dropdown(

                                component_id="state-filter",

                                title="Select State",

                                options=[],

                                value=[],

                                multi=True,

                                placeholder="Choose State"

                            ),

                            xl=3,
                            lg=6,
                            md=12,
                            sm=12,

                            className="mb-3"
                        ),

                        # =====================================
                        # PAYMENT FILTER
                        # =====================================

                        dbc.Col(

                            create_filter_dropdown(

                                component_id="payment-filter",

                                title="Payment Type",

                                options=[

                                    {
                                        "label": "Credit Card",
                                        "value": "credit_card"
                                    },

                                    {
                                        "label": "Debit Card",
                                        "value": "debit_card"
                                    },

                                    {
                                        "label": "Voucher",
                                        "value": "voucher"
                                    },

                                    {
                                        "label": "Boleto",
                                        "value": "boleto"
                                    }

                                ],

                                value=[],

                                multi=True,

                                placeholder="Choose Payment Type"

                            ),

                            xl=3,
                            lg=6,
                            md=12,
                            sm=12,

                            className="mb-3"
                        ),

                        # =====================================
                        # PRODUCT FILTER
                        # =====================================

                        dbc.Col(

                            create_filter_dropdown(

                                component_id="product-filter",

                                title="Product Category",

                                options=[],

                                value=[],

                                multi=True,

                                placeholder="Choose Product"

                            ),

                            xl=3,
                            lg=6,
                            md=12,
                            sm=12,

                            className="mb-3"
                        )

                    ],

                    className="g-4"
                ),

                # =============================================
                # REVENUE SLIDER
                # =============================================

                html.Div(

                    [

                        html.Div(

                            [

                                html.Div(

                                    [

                                        html.I(

                                            className="bi bi-currency-dollar",

                                            style={
                                                "fontSize": "18px",
                                                "color": "#2563EB",
                                                "marginRight": "8px"
                                            }
                                        ),

                                        html.Label(

                                            "Revenue Range",

                                            className="fw-bold mb-0",

                                            style={
                                                "color": "#111827",
                                                "fontSize": "15px"
                                            }
                                        )

                                    ],

                                    style={
                                        "display": "flex",
                                        "alignItems": "center"
                                    }
                                ),

                                html.Div(

                                    id="revenue-range-output",

                                    children="$0 - $1,000,000",

                                    style={
                                        "fontSize": "13px",
                                        "fontWeight": "600",
                                        "color": "#6B7280"
                                    }
                                )

                            ],

                            style={

                                "display": "flex",
                                "justifyContent": "space-between",
                                "alignItems": "center",

                                "marginBottom": "18px",

                                "flexWrap": "wrap",

                                "gap": "10px"
                            }
                        ),

                        dcc.RangeSlider(

                            id="revenue-slider",

                            min=0,
                            max=1000000,

                            step=50000,

                            value=[0, 1000000],

                            allowCross=False,

                            tooltip={
                                "placement": "bottom",
                                "always_visible": False
                            },

                            marks={

                                0: "0",

                                250000: "250K",

                                500000: "500K",

                                750000: "750K",

                                1000000: "1M"
                            }
                        )

                    ],

                    style={
                        "marginTop": "10px",
                        "padding": "0px 10px"
                    }
                ),

                # =============================================
                # ACTION BUTTONS
                # =============================================

                dbc.Row(

                    [

                        dbc.Col(

                            dbc.Button(

                                [

                                    html.I(
                                        className="bi bi-arrow-clockwise me-2"
                                    ),

                                    "Reset Filters"

                                ],

                                id="reset-filters-btn",

                                color="secondary",

                                className="rounded-3 fw-bold",

                                style={
                                    "padding": "10px 18px"
                                }

                            ),

                            width="auto"
                        ),

                        dbc.Col(

                            dbc.Button(

                                [

                                    html.I(
                                        className="bi bi-download me-2"
                                    ),

                                    "Export Filtered Data"

                                ],

                                id="export-filtered-btn",

                                color="primary",

                                className="rounded-3 fw-bold",

                                style={
                                    "padding": "10px 18px"
                                }

                            ),

                            width="auto"
                        )

                    ],

                    className="g-3 mt-3"
                ),

                # =============================================
                # STATUS BAR
                # =============================================

                create_status_bar()

            ],

            style={
                "padding": "28px"
            }
        ),

        className="border-0 shadow-sm rounded-4 mb-4",

        style={

            "backgroundColor": "#FFFFFF",

            "overflow": "visible"
        }
    )