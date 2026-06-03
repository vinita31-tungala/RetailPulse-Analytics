from dash import html
import dash_bootstrap_components as dbc


# =====================================================
# SIDEBAR
# =====================================================

def create_sidebar():

    return html.Div(

        [

            # =============================================
            # LOGO SECTION
            # =============================================

            html.Div([

                html.H2(
                    "Retail Analytics",
                    className="fw-bold text-white"
                ),

                html.P(
                    "Business Intelligence Platform",
                    className="text-light"
                )

            ],

            className="mb-5"),

            # =============================================
            # NAVIGATION
            # =============================================

            dbc.Nav(

                [

                    dbc.NavLink(
                        [
                            html.I(
                                className="bi bi-speedometer2 me-2"
                            ),
                            "Dashboard"
                        ],
                        href="/",
                        active="exact"
                    ),

                    dbc.NavLink(
                        [
                            html.I(
                                className="bi bi-people me-2"
                            ),
                            "Customers"
                        ],
                        href="/customers",
                        active="exact"
                    ),

                    dbc.NavLink(
                        [
                            html.I(
                                className="bi bi-bag-check me-2"
                            ),
                            "Orders"
                        ],
                        href="/orders",
                        active="exact"
                    ),

                    dbc.NavLink(
                        [
                            html.I(
                                className="bi bi-box-seam me-2"
                            ),
                            "Products"
                        ],
                        href="/products",
                        active="exact"
                    ),

                    dbc.NavLink(
                        [
                            html.I(
                                className="bi bi-bar-chart-line me-2"
                            ),
                            "Insights"
                        ],
                        href="/insights",
                        active="exact"
                    ),

                    dbc.NavLink(
                        [
                            html.I(
                                className="bi bi-file-earmark-text me-2"
                            ),
                            "Reports"
                        ],
                        href="/reports",
                        active="exact"
                    ),

                    dbc.NavLink(
                        [
                            html.I(
                                className="bi bi-gear me-2"
                            ),
                            "Settings"
                        ],
                        href="/settings",
                        active="exact"
                    )

                ],

                vertical=True,
                pills=True

            )

        ],

        style={

            "position": "fixed",
            "top": 0,
            "left": 0,
            "bottom": 0,

            "width": "280px",

            "padding": "30px 20px",

            "background": "linear-gradient(180deg, #111827, #1F2937)",

            "overflowY": "auto"

        }

    )