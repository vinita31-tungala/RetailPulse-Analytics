# =====================================================
# dashboard/components/loaders.py
# STEP-3 PROFESSIONAL LOADING STATES VERSION
# =====================================================

# =====================================================
# IMPORTS
# =====================================================

from dash import dcc, html
import dash_bootstrap_components as dbc


# =====================================================
# COMMON LOADER STYLE
# =====================================================

LOADER_STYLE = {
    "display": "flex",
    "alignItems": "center",
    "justifyContent": "center",
    "width": "100%",
    "minHeight": "120px"
}


# =====================================================
# PAGE LOADER
# =====================================================

def create_page_loader(component=None, height="100px"):

    """
    Professional reusable page loader.

    Supports:
        create_page_loader()
        create_page_loader(component)

    Used for:
        pages
        graphs
        tables
        async callbacks
    """

    # =================================================
    # SAFE FALLBACK
    # =================================================

    if component is None:
        component = html.Div()

    # =================================================
    # LOADING WRAPPER
    # =================================================

    return dcc.Loading(

        children=html.Div(
            component,
            style={
                "minHeight": height
            }
        ),

        type="circle",

        color="#2563EB",

        fullscreen=False,

        delay_show=250,

        delay_hide=200,

        className="dashboard-loader",

        style=LOADER_STYLE
    )


# =====================================================
# INLINE LOADER
# =====================================================

def create_inline_loader(text="Loading..."):

    return html.Div(

        [

            dbc.Spinner(
                color="primary",
                size="sm"
            ),

            html.Span(
                text,
                style={
                    "marginLeft": "10px",
                    "fontSize": "14px",
                    "fontWeight": "500",
                    "color": "#6B7280"
                }
            )

        ],

        style={
            "display": "flex",
            "alignItems": "center",
            "justifyContent": "center",
            "padding": "14px"
        }
    )


# =====================================================
# KPI CARD SKELETON
# =====================================================

def create_card_skeleton(height="170px"):

    return dbc.Card(

        dbc.CardBody(

            [

                html.Div(

                    className="shimmer",

                    style={

                        "height": "18px",

                        "width": "45%",

                        "borderRadius": "10px",

                        "backgroundColor": "#E5E7EB",

                        "marginBottom": "20px"
                    }
                ),

                html.Div(

                    className="shimmer",

                    style={

                        "height": "38px",

                        "width": "70%",

                        "borderRadius": "12px",

                        "backgroundColor": "#E5E7EB",

                        "marginBottom": "20px"
                    }
                ),

                html.Div(

                    className="shimmer",

                    style={

                        "height": "14px",

                        "width": "55%",

                        "borderRadius": "10px",

                        "backgroundColor": "#E5E7EB"
                    }
                )

            ]

        ),

        className="border-0 shadow-sm rounded-4",

        style={
            "height": height
        }
    )


# =====================================================
# CHART SKELETON
# =====================================================

def create_chart_skeleton(height="420px"):

    return dbc.Card(

        dbc.CardBody(

            [

                html.Div(

                    className="shimmer",

                    style={

                        "height": "24px",

                        "width": "40%",

                        "borderRadius": "10px",

                        "backgroundColor": "#E5E7EB",

                        "marginBottom": "28px"
                    }
                ),

                html.Div(

                    className="shimmer",

                    style={

                        "height": "320px",

                        "width": "100%",

                        "borderRadius": "18px",

                        "backgroundColor": "#E5E7EB"
                    }
                )

            ]

        ),

        className="border-0 shadow-sm rounded-4 h-100",

        style={
            "height": height
        }
    )


# =====================================================
# TABLE SKELETON
# =====================================================

def create_table_skeleton(rows=6):

    skeleton_rows = []

    # =================================================
    # HEADER
    # =================================================

    skeleton_rows.append(

        html.Div(

            className="shimmer",

            style={

                "height": "52px",

                "borderRadius": "14px",

                "backgroundColor": "#D1D5DB",

                "marginBottom": "18px",

                "width": "100%"
            }
        )
    )

    # =================================================
    # ROWS
    # =================================================

    for _ in range(rows):

        skeleton_rows.append(

            html.Div(

                className="shimmer",

                style={

                    "height": "48px",

                    "borderRadius": "12px",

                    "backgroundColor": "#E5E7EB",

                    "marginBottom": "12px",

                    "width": "100%"
                }
            )
        )

    return dbc.Card(

        dbc.CardBody(skeleton_rows),

        className="border-0 shadow-sm rounded-4"
    )


# =====================================================
# FULL PAGE SKELETON
# =====================================================

def create_dashboard_skeleton():

    return html.Div(

        [

            # =============================================
            # HERO SKELETON
            # =============================================

            html.Div(

                className="shimmer",

                style={

                    "height": "220px",

                    "borderRadius": "28px",

                    "backgroundColor": "#E5E7EB",

                    "marginBottom": "28px"
                }
            ),

            # =============================================
            # KPI ROW
            # =============================================

            dbc.Row(

                [

                    dbc.Col(
                        create_card_skeleton(),
                        xl=3,
                        lg=6,
                        md=6,
                        sm=12,
                        className="mb-4"
                    ),

                    dbc.Col(
                        create_card_skeleton(),
                        xl=3,
                        lg=6,
                        md=6,
                        sm=12,
                        className="mb-4"
                    ),

                    dbc.Col(
                        create_card_skeleton(),
                        xl=3,
                        lg=6,
                        md=6,
                        sm=12,
                        className="mb-4"
                    ),

                    dbc.Col(
                        create_card_skeleton(),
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
            # CHARTS
            # =============================================

            dbc.Row(

                [

                    dbc.Col(
                        create_chart_skeleton(),
                        xl=8,
                        lg=12,
                        className="mb-4"
                    ),

                    dbc.Col(
                        create_chart_skeleton(),
                        xl=4,
                        lg=12,
                        className="mb-4"
                    )

                ],

                className="g-4"
            )

        ]
    )