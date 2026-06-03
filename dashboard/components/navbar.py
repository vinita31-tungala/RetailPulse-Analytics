from dash import html
import dash_bootstrap_components as dbc


# =====================================================
# NAVBAR
# =====================================================

def create_navbar():

    return dbc.Navbar(

        dbc.Container([

            html.Div([

                html.H1(

                    [
                        html.I(
                            className="bi bi-shop me-3"
                        ),

                        "Retail Analytics Platform"
                    ],

                    className="fw-bold",

                    style={

                        "color": "white",
                        "fontSize": "42px"

                    }

                ),

                html.P(

                    "End-to-End Business Intelligence & Customer Analytics",

                    style={

                        "color": "#D1D5DB",
                        "fontSize": "16px"

                    }

                )

            ])

        ],

        fluid=True),

        color="dark",
        dark=True,

        style={

            "marginLeft": "280px",
            "padding": "20px"

        }

    )