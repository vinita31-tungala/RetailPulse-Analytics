# =====================================================
# IMPORTS
# =====================================================

from dash import html
import dash_bootstrap_components as dbc


# =====================================================
# PROFILE PAGE
# =====================================================

def profile_page():

    return html.Div(

        [

            # =================================================
            # PROFILE HERO
            # =================================================

            dbc.Card(

                dbc.CardBody(

                    [

                        dbc.Row(

                            [

                                dbc.Col(

                                    html.Div(

                                        html.I(

                                            className="bi bi-person-circle",

                                            style={
                                                "fontSize": "90px",
                                                "color": "white"
                                            }
                                        ),

                                        style={

                                            "width": "130px",
                                            "height": "130px",

                                            "borderRadius": "50%",

                                            "background": "rgba(255,255,255,0.15)",

                                            "display": "flex",
                                            "alignItems": "center",
                                            "justifyContent": "center"
                                        }
                                    ),

                                    md=2,
                                    sm=12,

                                    className="d-flex justify-content-center align-items-center mb-3"
                                ),

                                dbc.Col(

                                    [

                                        html.H2(

                                            "Vinita Tungala",

                                            className="fw-bold text-white mb-2"
                                        ),

                                        html.P(

                                            "Senior Retail Analytics Administrator",

                                            className="mb-2",

                                            style={
                                                "fontSize": "18px",
                                                "color": "rgba(255,255,255,0.85)"
                                            }
                                        ),

                                        html.Div(

                                            [

                                                dbc.Badge(
                                                    "Enterprise Access",
                                                    color="light",
                                                    className="me-2"
                                                ),

                                                dbc.Badge(
                                                    "AI Insights Enabled",
                                                    color="success"
                                                )

                                            ]
                                        )

                                    ],

                                    md=10,
                                    sm=12,

                                    className="d-flex flex-column justify-content-center"
                                )

                            ],

                            align="center"
                        )

                    ],

                    style={
                        "padding": "40px"
                    }
                ),

                className="border-0 shadow-sm rounded-5 mb-4",

                style={
                    "background": "linear-gradient(135deg, #111827, #2563EB)"
                }
            ),

            # =================================================
            # PROFILE CONTENT
            # =================================================

            dbc.Row(

                [

                    # =============================================
                    # ACCOUNT DETAILS
                    # =============================================

                    dbc.Col(

                        dbc.Card(

                            dbc.CardBody(

                                [

                                    html.H4(

                                        "Account Information",

                                        className="fw-bold mb-4"
                                    ),

                                    dbc.Row(

                                        [

                                            dbc.Col(

                                                [

                                                    html.Label(
                                                        "First Name",
                                                        className="fw-semibold mb-2"
                                                    ),

                                                    dbc.Input(
                                                        value="Vinita",
                                                        className="auth-input"
                                                    )

                                                ],

                                                md=6,
                                                className="mb-3"
                                            ),

                                            dbc.Col(

                                                [

                                                    html.Label(
                                                        "Last Name",
                                                        className="fw-semibold mb-2"
                                                    ),

                                                    dbc.Input(
                                                        value="Tungala",
                                                        className="auth-input"
                                                    )

                                                ],

                                                md=6,
                                                className="mb-3"
                                            )

                                        ]
                                    ),

                                    html.Label(
                                        "Email Address",
                                        className="fw-semibold mb-2"
                                    ),

                                    dbc.Input(
                                        value="vinita@retailanalytics.com",
                                        className="auth-input mb-3"
                                    ),

                                    html.Label(
                                        "Role",
                                        className="fw-semibold mb-2"
                                    ),

                                    dbc.Input(
                                        value="Platform Administrator",
                                        className="auth-input mb-4"
                                    ),

                                    dbc.Button(

                                        [

                                            html.I(
                                                className="bi bi-save-fill me-2"
                                            ),

                                            "Save Changes"

                                        ],

                                        color="primary",

                                        className="px-4 py-2 rounded-4"
                                    )

                                ],

                                style={
                                    "padding": "32px"
                                }
                            ),

                            className="border-0 shadow-sm rounded-5 h-100"
                        ),

                        lg=8,
                        md=12,

                        className="mb-4"
                    ),

                    # =============================================
                    # SECURITY PANEL
                    # =============================================

                    dbc.Col(

                        dbc.Card(

                            dbc.CardBody(

                                [

                                    html.H4(

                                        "Security",

                                        className="fw-bold mb-4"
                                    ),

                                    dbc.ListGroup(

                                        [

                                            dbc.ListGroupItem(

                                                [

                                                    html.Div(

                                                        [

                                                            html.Div(

                                                                [

                                                                    html.H6(
                                                                        "Two-Factor Authentication",
                                                                        className="fw-bold mb-1"
                                                                    ),

                                                                    html.Small(
                                                                        "Extra account protection layer."
                                                                    )

                                                                ]
                                                            ),

                                                            dbc.Switch(
                                                                value=True
                                                            )

                                                        ],

                                                        style={
                                                            "display": "flex",
                                                            "justifyContent": "space-between",
                                                            "alignItems": "center"
                                                        }
                                                    )

                                                ],

                                                className="border-0 px-0"
                                            ),

                                            dbc.ListGroupItem(

                                                [

                                                    html.Div(

                                                        [

                                                            html.Div(

                                                                [

                                                                    html.H6(
                                                                        "Login Alerts",
                                                                        className="fw-bold mb-1"
                                                                    ),

                                                                    html.Small(
                                                                        "Receive suspicious login notifications."
                                                                    )

                                                                ]
                                                            ),

                                                            dbc.Switch(
                                                                value=True
                                                            )

                                                        ],

                                                        style={
                                                            "display": "flex",
                                                            "justifyContent": "space-between",
                                                            "alignItems": "center"
                                                        }
                                                    )

                                                ],

                                                className="border-0 px-0"
                                            )

                                        ],

                                        flush=True
                                    ),

                                    html.Hr(),

                                    dbc.Button(

                                        [

                                            html.I(
                                                className="bi bi-box-arrow-right me-2"
                                            ),

                                            "Logout"

                                        ],

                                        color="danger",

                                        className="w-100 rounded-4"
                                    )

                                ],

                                style={
                                    "padding": "32px"
                                }
                            ),

                            className="border-0 shadow-sm rounded-5 h-100"
                        ),

                        lg=4,
                        md=12,

                        className="mb-4"
                    )

                ]
            )

        ],

        style={
            "padding": "28px",
            "backgroundColor": "#F3F4F6",
            "minHeight": "100vh"
        }
    )