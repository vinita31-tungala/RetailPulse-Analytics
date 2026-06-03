# =====================================================
# AUTH CALLBACKS
# FINAL PROFESSIONAL STABLE VERSION
# =====================================================

import re

from dash import (
    Input,
    Output,
    State,
    html
)

from dash.exceptions import PreventUpdate
import dash_bootstrap_components as dbc


# =====================================================
# REGISTER AUTH CALLBACKS
# =====================================================

def register_auth_callbacks(app):

    # =================================================
    # LOGIN CALLBACK
    # =================================================

    @app.callback(

        [

            Output(
                "login-error-message",
                "children"
            ),

            Output(
                "auth-store",
                "data",
                allow_duplicate=True
            ),

            Output(
                "url",
                "pathname",
                allow_duplicate=True
            )

        ],

        Input(
            "login-submit-btn",
            "n_clicks"
        ),

        [

            State(
                "login-email",
                "value"
            ),

            State(
                "login-password",
                "value"
            )

        ],

        prevent_initial_call=True
    )
    def login_user(
        n_clicks,
        email,
        password
    ):

        if not n_clicks:
            raise PreventUpdate

        # =============================================
        # EMPTY VALIDATION
        # =============================================

        if not email or not password:

            return (

                dbc.Alert(

                    "Email and password are required.",

                    color="danger",

                    className="rounded-4"
                ),

                {"authenticated": False},

                "/login"
            )

        # =============================================
        # PASSWORD VALIDATION
        # =============================================

        password_pattern = (

            r"^(?=.*[a-z])"
            r"(?=.*[A-Z])"
            r"(?=.*\d)"
            r"(?=.*[@$!%*?&])"
            r"[A-Za-z\d@$!%*?&]{6,}$"
        )

        if not re.match(password_pattern, password):

            return (

                dbc.Alert(

                    [

                        html.H6(
                            "Weak Password",
                            className="fw-bold mb-2"
                        ),

                        html.Ul(

                            [

                                html.Li(
                                    "Minimum 6 characters"
                                ),

                                html.Li(
                                    "At least 1 uppercase letter"
                                ),

                                html.Li(
                                    "At least 1 lowercase letter"
                                ),

                                html.Li(
                                    "At least 1 number"
                                ),

                                html.Li(
                                    "At least 1 special character"
                                )

                            ],

                            style={
                                "marginBottom": "0"
                            }
                        )

                    ],

                    color="warning",

                    className="rounded-4"
                ),

                {"authenticated": False},

                "/login"
            )

        # =============================================
        # SUCCESS LOGIN
        # =============================================

        return (

            dbc.Alert(

                "Login successful.",

                color="success",

                className="rounded-4"
            ),

            {"authenticated": True},

            "/"
        )

    # =================================================
    # REGISTER CALLBACK
    # =================================================

    @app.callback(

        [

            Output(
                "register-error-message",
                "children"
            ),

            Output(
                "url",
                "pathname",
                allow_duplicate=True
            )

        ],

        Input(
            "register-submit-btn",
            "n_clicks"
        ),

        [

            State(
                "register-email",
                "value"
            ),

            State(
                "register-password",
                "value"
            ),

            State(
                "register-confirm-password",
                "value"
            )

        ],

        prevent_initial_call=True
    )
    def register_user(

        n_clicks,
        email,
        password,
        confirm_password

    ):

        if not n_clicks:
            raise PreventUpdate

        # =============================================
        # EMAIL VALIDATION
        # =============================================

        if not email:

            return (

                dbc.Alert(

                    "Email is required.",

                    color="danger",

                    className="rounded-4"
                ),

                "/register"
            )

        # =============================================
        # PASSWORD VALIDATION
        # =============================================

        password_pattern = (

            r"^(?=.*[a-z])"
            r"(?=.*[A-Z])"
            r"(?=.*\d)"
            r"(?=.*[@$!%*?&])"
            r"[A-Za-z\d@$!%*?&]{6,}$"
        )

        if not password or not re.match(
            password_pattern,
            password
        ):

            return (

                dbc.Alert(

                    [

                        html.H6(
                            "Weak Password",
                            className="fw-bold mb-2"
                        ),

                        html.Ul(

                            [

                                html.Li(
                                    "Minimum 6 characters"
                                ),

                                html.Li(
                                    "At least 1 uppercase letter"
                                ),

                                html.Li(
                                    "At least 1 lowercase letter"
                                ),

                                html.Li(
                                    "At least 1 number"
                                ),

                                html.Li(
                                    "At least 1 special character"
                                )

                            ],

                            style={
                                "marginBottom": "0"
                            }
                        )

                    ],

                    color="warning",

                    className="rounded-4"
                ),

                "/register"
            )

        # =============================================
        # PASSWORD MATCH CHECK
        # =============================================

        if password != confirm_password:

            return (

                dbc.Alert(

                    "Passwords do not match.",

                    color="danger",

                    className="rounded-4"
                ),

                "/register"
            )

        # =============================================
        # SUCCESS
        # =============================================

        return (

            dbc.Alert(

                "Account created successfully.",

                color="success",

                className="rounded-4"
            ),

            "/login"
        )

    # =================================================
    # LOGOUT CALLBACK
    # =================================================

    @app.callback(

        [

            Output(
                "auth-store",
                "data",
                allow_duplicate=True
            ),

            Output(
                "url",
                "pathname",
                allow_duplicate=True
            )

        ],

        Input(
            "sidebar-logout-btn",
            "n_clicks"
        ),

        prevent_initial_call=True
    )
    def logout_user(n_clicks):

        if not n_clicks:
            raise PreventUpdate

        return (

            {"authenticated": False},

            "/login"
        )