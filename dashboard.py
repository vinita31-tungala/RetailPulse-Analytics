# Updated `dashboard.py`
import dash
from dash import html, dcc, Input, Output
import dash_bootstrap_components as dbc
import plotly.express as px
import pandas as pd
import requests


# =====================================================
# DASH APP CONFIG
# =====================================================

app = dash.Dash(
    __name__,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    suppress_callback_exceptions=True
)

server = app.server


# =====================================================
# API CONFIG
# =====================================================

BASE_URL = "http://127.0.0.1:5000/api"


# =====================================================
# COLORS
# =====================================================

BACKGROUND_COLOR = "#f4f6f9"
SIDEBAR_COLOR = "#111827"
CARD_COLOR = "#ffffff"
TEXT_DARK = "#000000"
ACCENT_COLOR = "#0d6efd"


# =====================================================
# SAFE API FUNCTIONS
# =====================================================


def fetch_dataframe(endpoint):

    try:

        response = requests.get(
            f"{BASE_URL}/{endpoint}",
            timeout=10
        )

        response.raise_for_status()

        return pd.DataFrame(response.json())

    except Exception as e:

        print(f"Error loading {endpoint}: {e}")

        return pd.DataFrame()



def fetch_json(endpoint):

    try:

        response = requests.get(
            f"{BASE_URL}/{endpoint}",
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except Exception as e:

        print(f"Error loading {endpoint}: {e}")

        return {}


# =====================================================
# LOAD DATA
# =====================================================

kpis = fetch_json("kpis")

monthly_revenue_df = fetch_dataframe(
    "monthly-revenue"
)

payment_df = fetch_dataframe(
    "payment-analysis"
)

products_df = fetch_dataframe(
    "top-products"
)

customers_df = fetch_dataframe(
    "top-customers"
)

state_df = fetch_dataframe(
    "revenue-by-state"
)


# =====================================================
# COMMON CHART STYLE
# =====================================================

COMMON_LAYOUT = {

    "paper_bgcolor": CARD_COLOR,
    "plot_bgcolor": CARD_COLOR,

    "font": {
        "color": TEXT_DARK,
        "size": 12
    },

    "title": {
        "x": 0.5,
        "xanchor": "center"
    },

    "margin": {
        "l": 30,
        "r": 20,
        "t": 60,
        "b": 30
    }
}


# =====================================================
# CHARTS
# =====================================================

revenue_fig = px.line(
    monthly_revenue_df,
    x="month",
    y="revenue",
    markers=True,
    title="Monthly Revenue Trend"
)

revenue_fig.update_layout(**COMMON_LAYOUT)


payment_fig = px.pie(
    payment_df,
    names="payment_type",
    values="total_revenue",
    hole=0.5,
    title="Payment Distribution"
)

payment_fig.update_layout(**COMMON_LAYOUT)


products_fig = px.bar(
    products_df.head(10),
    x="product_id",
    y="total_sales",
    title="Top Selling Products"
)

products_fig.update_layout(**COMMON_LAYOUT)


state_fig = px.bar(
    state_df,
    x="customer_state",
    y="revenue",
    title="Revenue by State"
)

state_fig.update_layout(**COMMON_LAYOUT)


# =====================================================
# KPI CARD
# =====================================================


def create_kpi_card(title, value):

    return dbc.Card(

        dbc.CardBody([

            html.H6(
                title,
                className="text-center text-muted"
            ),

            html.H3(
                value,
                className="text-center fw-bold"
            )

        ]),

        style={
            "borderRadius": "15px",
            "border": "none",
            "boxShadow": "0px 3px 10px rgba(0,0,0,0.1)",
            "backgroundColor": CARD_COLOR
        }
    )


# =====================================================
# SIDEBAR
# =====================================================

sidebar = html.Div(

    [

        html.H2(
            "Retail Analytics",
            className="text-white fw-bold mb-4"
        ),

        html.Hr(style={"borderColor": "white"}),

        dbc.Nav(

            [

                dbc.NavLink(
                    [
                        html.I(className="bi bi-speedometer2 me-2"),
                        "Dashboard"
                    ],
                    href="/",
                    active="exact"
                ),

                dbc.NavLink(
                    [
                        html.I(className="bi bi-people-fill me-2"),
                        "Customers"
                    ],
                    href="/customers",
                    active="exact"
                ),

                dbc.NavLink(
                    [
                        html.I(className="bi bi-cart-fill me-2"),
                        "Orders"
                    ],
                    href="/orders",
                    active="exact"
                ),

                dbc.NavLink(
                    [
                        html.I(className="bi bi-box-seam me-2"),
                        "Products"
                    ],
                    href="/products",
                    active="exact"
                ),

                dbc.NavLink(
                    [
                        html.I(className="bi bi-bar-chart-fill me-2"),
                        "Insights"
                    ],
                    href="/insights",
                    active="exact"
                ),

                dbc.NavLink(
                    [
                        html.I(className="bi bi-file-earmark-text-fill me-2"),
                        "Reports"
                    ],
                    href="/reports",
                    active="exact"
                ),

                dbc.NavLink(
                    [
                        html.I(className="bi bi-gear-fill me-2"),
                        "Settings"
                    ],
                    href="/settings",
                    active="exact"
                )

            ],

            vertical=True,
            pills=True,
            className="fs-5"
        )

    ],

    style={

        "position": "fixed",
        "top": 0,
        "left": 0,
        "bottom": 0,

        "width": "18rem",

        "padding": "2rem 1rem",

        "backgroundColor": SIDEBAR_COLOR
    }
)


# =====================================================
# DASHBOARD PAGE
# =====================================================


def dashboard_page():

    return html.Div([

        # ==============================================
        # MAIN TITLE
        # ==============================================

        html.Div([

            html.Div([

                html.Span(
                    "🛒",
                    style={
                        "fontSize": "50px",
                        "marginRight": "15px"
                    }
                ),

                html.Div([

                    html.H1(
                        "Retail Analytics Platform",
                        style={
                            "color": "white",
                            "fontWeight": "bold",
                            "fontSize": "42px",
                            "marginBottom": "0px"
                        }
                    ),

                    html.P(
                        "End-to-End Business Intelligence & Customer Analytics",
                        style={
                            "color": "white",
                            "fontSize": "18px",
                            "marginTop": "5px"
                        }
                    )

                ])

            ],

            style={
                "display": "flex",
                "alignItems": "center"
            }),

        ],

        style={
            "background": "linear-gradient(90deg, #0d6efd, #6610f2)",
            "padding": "30px",
            "borderRadius": "20px",
            "marginBottom": "30px"
        }),


        # ==============================================
        # PAGE TITLE
        # ==============================================

        html.H2(
            "Dashboard Overview",
            className="fw-bold text-dark mb-4"
        ),


        # ==============================================
        # KPI SECTION
        # ==============================================

        dbc.Row([

            dbc.Col(
                create_kpi_card(
                    "Total Revenue",
                    f"${kpis.get('total_revenue', 0):,.2f}"
                ),
                width=3
            ),

            dbc.Col(
                create_kpi_card(
                    "Orders",
                    f"{kpis.get('total_orders', 0):,}"
                ),
                width=3
            ),

            dbc.Col(
                create_kpi_card(
                    "Customers",
                    f"{kpis.get('total_customers', 0):,}"
                ),
                width=3
            ),

            dbc.Col(
                create_kpi_card(
                    "Avg Order Value",
                    f"${kpis.get('average_order_value', 0):,.2f}"
                ),
                width=3
            )

        ], className="mb-4"),


        # ==============================================
        # CHARTS ROW 1
        # ==============================================

        dbc.Row([

            dbc.Col([

                dbc.Card([

                    dbc.CardBody([

                        dcc.Graph(
                            figure=revenue_fig
                        )

                    ])

                ], style={
                    "borderRadius": "15px",
                    "border": "none"
                })

            ], width=8),


            dbc.Col([

                dbc.Card([

                    dbc.CardBody([

                        dcc.Graph(
                            figure=payment_fig
                        )

                    ])

                ], style={
                    "borderRadius": "15px",
                    "border": "none"
                })

            ], width=4)

        ], className="mb-4"),


        # ==============================================
        # CHARTS ROW 2
        # ==============================================

        dbc.Row([

            dbc.Col([

                dbc.Card([

                    dbc.CardBody([

                        dcc.Graph(
                            figure=products_fig
                        )

                    ])

                ], style={
                    "borderRadius": "15px",
                    "border": "none"
                })

            ], width=6),


            dbc.Col([

                dbc.Card([

                    dbc.CardBody([

                        dcc.Graph(
                            figure=state_fig
                        )

                    ])

                ], style={
                    "borderRadius": "15px",
                    "border": "none"
                })

            ], width=6)

        ], className="mb-4"),


        # ==============================================
        # CUSTOMER TABLE
        # ==============================================

        dbc.Card([

            dbc.CardBody([

                html.H4(
                    "Top Customers",
                    className="fw-bold mb-4"
                ),

                dbc.Table.from_dataframe(
                    customers_df.head(10),
                    striped=True,
                    bordered=False,
                    hover=True,
                    responsive=True,
                    className="table table-striped"
                )

            ])

        ], style={
            "borderRadius": "15px",
            "border": "none"
        })

    ])




def customers_page():

    # =================================================
    # CUSTOMER STATE ANALYSIS
    # =================================================

    customer_state_df = customers_df.groupby(
        "customer_state"
    ).size().reset_index(name="total_customers")


    # =================================================
    # CUSTOMER STATE BAR CHART
    # =================================================

    state_customer_fig = px.bar(

        customer_state_df.sort_values(
            by="total_customers",
            ascending=False
        ).head(10),

        x="customer_state",
        y="total_customers",

        title="Top Customer States",

        text_auto=True
    )

    state_customer_fig.update_layout(

        paper_bgcolor="white",
        plot_bgcolor="white",

        font=dict(
            color="black"
        ),

        title_x=0.5
    )


    # =================================================
    # CUSTOMER DISTRIBUTION PIE CHART
    # =================================================

    pie_fig = px.pie(

        customer_state_df.head(5),

        names="customer_state",
        values="total_customers",

        hole=0.5,

        title="Customer Distribution"
    )

    pie_fig.update_layout(

        paper_bgcolor="white",

        font=dict(
            color="black"
        ),

        title_x=0.5
    )


    # =================================================
    # PAGE UI
    # =================================================

    return html.Div([


        # =============================================
        # PAGE TITLE
        # =============================================

        html.H1(

            "Customers Analytics",

            className="fw-bold text-dark mb-2"
        ),


        html.P(

            "Comprehensive customer behavior and regional analytics",

            className="text-muted mb-4"
        ),


        # =============================================
        # KPI SECTION
        # =============================================

        dbc.Row([


            dbc.Col(

                create_kpi_card(

                    "Total Customers",

                    f"{customers_df['customer_id'].nunique():,}"
                ),

                width=4
            ),


            dbc.Col(

                create_kpi_card(

                    "Top State",

                    customer_state_df.sort_values(

                        by="total_customers",

                        ascending=False

                    ).iloc[0]["customer_state"]
                ),

                width=4
            ),


            dbc.Col(

                create_kpi_card(

                    "Customer States",

                    f"{customer_state_df['customer_state'].nunique()}"
                ),

                width=4
            )

        ], className="mb-4"),


        # =============================================
        # CHART SECTION
        # =============================================

        dbc.Row([


            dbc.Col([

                dbc.Card([

                    dbc.CardBody([

                        dcc.Graph(
                            figure=state_customer_fig
                        )

                    ])

                ],

                style={

                    "borderRadius": "15px",

                    "border": "none",

                    "boxShadow": "0px 2px 10px rgba(0,0,0,0.1)"
                })

            ], width=7),



            dbc.Col([

                dbc.Card([

                    dbc.CardBody([

                        dcc.Graph(
                            figure=pie_fig
                        )

                    ])

                ],

                style={

                    "borderRadius": "15px",

                    "border": "none",

                    "boxShadow": "0px 2px 10px rgba(0,0,0,0.1)"
                })

            ], width=5)

        ], className="mb-4"),


        # =============================================
        # TABLE SECTION
        # =============================================

        dbc.Card([

            dbc.CardBody([

                html.H4(

                    "Top Customers",

                    className="fw-bold mb-4"
                ),


                dbc.Table.from_dataframe(

                    customers_df.head(15),

                    striped=True,

                    bordered=False,

                    hover=True,

                    responsive=True,

                    className="table table-striped"
                )

            ])

        ],

        style={

            "borderRadius": "15px",

            "border": "none",

            "boxShadow": "0px 2px 10px rgba(0,0,0,0.1)"
        })

    ])
# =====================================================
# SIMPLE PAGES
# =====================================================


def simple_page(title):

    return html.Div([

        html.H1(
            title,
            className="fw-bold text-dark"
        ),

        html.Hr(),

        html.H4(
            f"{title} Section",
            className="text-muted"
        )

    ])


# =====================================================
# MAIN CONTENT AREA
# =====================================================

content = html.Div(
    id="page-content",
    style={
        "marginLeft": "19rem",
        "padding": "2rem",
        "backgroundColor": BACKGROUND_COLOR,
        "minHeight": "100vh"
    }
)


# =====================================================
# APP LAYOUT
# =====================================================

app.layout = html.Div([

    dcc.Location(id="url"),

    sidebar,

    content

])


# =====================================================
# PAGE ROUTING
# =====================================================

@app.callback(
    Output("page-content", "children"),
    Input("url", "pathname")
)

def display_page(pathname):

    if pathname == "/customers":
        return customers_page()

    elif pathname == "/orders":
        return simple_page("Orders")

    elif pathname == "/products":
        return simple_page("Products")

    elif pathname == "/insights":
        return simple_page("Insights")

    elif pathname == "/reports":
        return simple_page("Reports")

    elif pathname == "/settings":
        return simple_page("Settings")

    return dashboard_page()


# =====================================================
# MAIN
# =====================================================

if __name__ == "__main__":

    app.run(
        debug=True,
        port=8050
    )

