# dashboard/components/forms.py

# =====================================================
# IMPORTS
# =====================================================

from dash import html, dcc
import dash_bootstrap_components as dbc


# =====================================================
# LOGIN FORM
# =====================================================

def create_login_form():

    return dbc.Card(

        dbc.CardBody(

            [

                html.Div(

                    [

                        html.H2(

                            "Welcome Back",

                            className="fw-bold mb-2"
                        ),

                        html.P(

                            "Login to access the analytics platform.",

                            className="text-muted mb-4"
                        )
                    ]
                ),

                dbc.Label(

                    "Email Address",

                    className="fw-semibold"
                ),

                dbc.Input(

                    id="login-email",

                    type="email",

                    placeholder="Enter your email",

                    className="mb-3"
                ),

                dbc.Label(

                    "Password",

                    className="fw-semibold"
                ),

                dbc.Input(

                    id="login-password",

                    type="password",

                    placeholder="Enter your password",

                    className="mb-4"
                ),

                dbc.Button(

                    [

                        html.I(
                            className="bi bi-box-arrow-in-right me-2"
                        ),

                        "Login"
                    ],

                    id="login-button",

                    color="primary",

                    className="w-100",

                    size="lg"
                ),

                html.Div(

                    id="login-message",

                    className="mt-3"
                )
            ],

            style={
                "padding": "32px"
            }
        ),

        className="border-0 shadow-sm rounded-4"
    )


# =====================================================
# REGISTER FORM
# =====================================================

def create_register_form():

    return dbc.Card(

        dbc.CardBody(

            [

                html.Div(

                    [

                        html.H2(

                            "Create Account",

                            className="fw-bold mb-2"
                        ),

                        html.P(

                            "Register for dashboard access.",

                            className="text-muted mb-4"
                        )
                    ]
                ),

                dbc.Label(
                    "Full Name",
                    className="fw-semibold"
                ),

                dbc.Input(

                    id="register-name",

                    type="text",

                    placeholder="Enter full name",

                    className="mb-3"
                ),

                dbc.Label(
                    "Email Address",
                    className="fw-semibold"
                ),

                dbc.Input(

                    id="register-email",

                    type="email",

                    placeholder="Enter email",

                    className="mb-3"
                ),

                dbc.Label(
                    "Password",
                    className="fw-semibold"
                ),

                dbc.Input(

                    id="register-password",

                    type="password",

                    placeholder="Create password",

                    className="mb-4"
                ),

                dbc.Button(

                    [

                        html.I(
                            className="bi bi-person-plus-fill me-2"
                        ),

                        "Create Account"
                    ],

                    id="register-button",

                    color="primary",

                    className="w-100",

                    size="lg"
                ),

                html.Div(

                    id="register-message",

                    className="mt-3"
                )
            ],

            style={
                "padding": "32px"
            }
        ),

        className="border-0 shadow-sm rounded-4"
    )