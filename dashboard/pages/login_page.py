# =====================================================
# LOGIN PAGE (FINAL STABLE REDIRECT VERSION)
# =====================================================

# =====================================================
# IMPORTS
# =====================================================

from dash import html, dcc
import dash_bootstrap_components as dbc


# =====================================================
# LOGIN PAGE
# =====================================================

def login_page():

    return html.Div(

        [

            # =================================================
            # REDIRECT HELPER
            # =================================================

            dcc.Location(
                id="login-redirect",
                refresh=True
            ),

            # =================================================
            # LEFT PANEL
            # =================================================

            html.Div(

                [

                    html.Div(

                        [

                            # LOGO
                            html.Div(

                                [

                                    html.I(
                                        className="bi bi-bar-chart-fill",
                                        style={
                                            "fontSize": "42px",
                                            "color": "white"
                                        }
                                    )

                                ],

                                style={
                                    "width": "90px",
                                    "height": "90px",
                                    "borderRadius": "24px",
                                    "background": "rgba(255,255,255,0.12)",
                                    "display": "flex",
                                    "alignItems": "center",
                                    "justifyContent": "center",
                                    "backdropFilter": "blur(12px)",
                                    "marginBottom": "28px"
                                }
                            ),

                            # TITLE
                            html.H1(

                                "Retail Analytics Platform",

                                style={
                                    "fontSize": "46px",
                                    "fontWeight": "800",
                                    "lineHeight": "1.2",
                                    "color": "white",
                                    "marginBottom": "20px"
                                }
                            ),

                            # DESCRIPTION
                            html.P(

                                "Track revenue, monitor orders, analyze customers, and generate intelligent business insights from one unified dashboard.",

                                style={
                                    "fontSize": "18px",
                                    "lineHeight": "1.8",
                                    "color": "rgba(255,255,255,0.85)",
                                    "maxWidth": "540px"
                                }
                            ),

                            # FEATURES
                            html.Div(

                                [

                                    # FEATURE 1
                                    html.Div(

                                        [

                                            html.I(
                                                className="bi bi-graph-up-arrow",
                                                style={
                                                    "fontSize": "22px",
                                                    "color": "#60A5FA"
                                                }
                                            ),

                                            html.Div(

                                                [

                                                    html.H5(
                                                        "Real-Time Analytics",
                                                        style={
                                                            "color": "white",
                                                            "fontWeight": "700",
                                                            "marginBottom": "4px"
                                                        }
                                                    ),

                                                    html.P(
                                                        "Monitor business growth instantly.",
                                                        style={
                                                            "color": "rgba(255,255,255,0.75)",
                                                            "margin": "0"
                                                        }
                                                    )

                                                ]
                                            )

                                        ],

                                        style={
                                            "display": "flex",
                                            "gap": "16px",
                                            "marginBottom": "24px",
                                            "alignItems": "center"
                                        }
                                    ),

                                    # FEATURE 2
                                    html.Div(

                                        [

                                            html.I(
                                                className="bi bi-shield-check",
                                                style={
                                                    "fontSize": "22px",
                                                    "color": "#34D399"
                                                }
                                            ),

                                            html.Div(

                                                [

                                                    html.H5(
                                                        "Secure Authentication",
                                                        style={
                                                            "color": "white",
                                                            "fontWeight": "700",
                                                            "marginBottom": "4px"
                                                        }
                                                    ),

                                                    html.P(
                                                        "Enterprise-grade access protection.",
                                                        style={
                                                            "color": "rgba(255,255,255,0.75)",
                                                            "margin": "0"
                                                        }
                                                    )

                                                ]
                                            )

                                        ],

                                        style={
                                            "display": "flex",
                                            "gap": "16px",
                                            "alignItems": "center"
                                        }
                                    )

                                ],

                                style={
                                    "marginTop": "50px"
                                }
                            )

                        ],

                        style={
                            "maxWidth": "650px"
                        }
                    )

                ],

                className="login-left-panel",

                style={
                    "flex": "1",
                    "padding": "80px",
                    "display": "flex",
                    "alignItems": "center",
                    "justifyContent": "center",
                    "background": "linear-gradient(135deg, #111827, #2563EB)"
                }
            ),

            # =================================================
            # RIGHT LOGIN CARD
            # =================================================

            html.Div(

                [

                    dbc.Card(

                        dbc.CardBody(

                            [

                                # =========================================
                                # LOGO
                                # =========================================

                                html.Div(

                                    [

                                        html.Div(

                                            html.I(
                                                className="bi bi-shield-lock-fill",
                                                style={
                                                    "fontSize": "34px",
                                                    "color": "white"
                                                }
                                            ),

                                            style={
                                                "width": "78px",
                                                "height": "78px",
                                                "borderRadius": "24px",
                                                "background": "linear-gradient(135deg, #2563EB, #7C3AED)",
                                                "display": "flex",
                                                "alignItems": "center",
                                                "justifyContent": "center",
                                                "margin": "0 auto 24px auto"
                                            }
                                        ),

                                        html.H2(
                                            "Welcome Back",
                                            className="fw-bold text-center",
                                            style={
                                                "color": "#111827",
                                                "marginBottom": "10px"
                                            }
                                        ),

                                        html.P(
                                            "Sign in to continue to your dashboard",
                                            className="text-center",
                                            style={
                                                "color": "#6B7280",
                                                "fontSize": "15px",
                                                "marginBottom": "34px"
                                            }
                                        )

                                    ]
                                ),

                                # =========================================
                                # EMAIL
                                # =========================================

                                html.Div(

                                    [

                                        html.Label(
                                            "Email Address",
                                            className="fw-semibold mb-2",
                                            style={
                                                "color": "#374151"
                                            }
                                        ),

                                        dbc.InputGroup(

                                            [

                                                dbc.InputGroupText(
                                                    html.I(
                                                        className="bi bi-envelope-fill"
                                                    ),

                                                    style={
                                                        "backgroundColor": "#F9FAFB",
                                                        "border": "1px solid #D1D5DB"
                                                    }
                                                ),

                                                dbc.Input(
                                                    id="login-email",
                                                    type="email",
                                                    placeholder="Enter your email",
                                                    className="auth-input"
                                                )

                                            ],

                                            className="mb-4"
                                        )

                                    ]
                                ),

                                # =========================================
                                # PASSWORD
                                # =========================================

                                html.Div(

                                    [

                                        html.Div(

                                            [

                                                html.Label(
                                                    "Password",
                                                    className="fw-semibold mb-2",
                                                    style={
                                                        "color": "#374151"
                                                    }
                                                ),

                                                html.A(
                                                    "Forgot Password?",
                                                    href="#",
                                                    style={
                                                        "fontSize": "14px",
                                                        "textDecoration": "none",
                                                        "color": "#2563EB",
                                                        "fontWeight": "600"
                                                    }
                                                )

                                            ],

                                            style={
                                                "display": "flex",
                                                "justifyContent": "space-between",
                                                "alignItems": "center"
                                            }
                                        ),

                                        dbc.InputGroup(

                                            [

                                                dbc.InputGroupText(
                                                    html.I(
                                                        className="bi bi-lock-fill"
                                                    ),

                                                    style={
                                                        "backgroundColor": "#F9FAFB",
                                                        "border": "1px solid #D1D5DB"
                                                    }
                                                ),

                                                dbc.Input(
                                                    id="login-password",
                                                    type="password",
                                                    placeholder="Enter your password",
                                                    className="auth-input"
                                                ),

                                                dbc.Button(
                                                    html.I(
                                                        className="bi bi-eye-fill"
                                                    ),

                                                    id="toggle-login-password",

                                                    n_clicks=0,

                                                    color="light",

                                                    style={
                                                        "border": "1px solid #D1D5DB",
                                                        "backgroundColor": "#F9FAFB"
                                                    }
                                                )

                                            ],

                                            className="mb-3"
                                        )

                                    ]
                                ),

                                # =========================================
                                # REMEMBER
                                # =========================================

                                html.Div(

                                    [

                                        dbc.Checkbox(
                                            id="remember-me",
                                            value=True,
                                            className="me-2"
                                        ),

                                        html.Label(
                                            "Keep me signed in",
                                            style={
                                                "fontSize": "14px",
                                                "color": "#4B5563"
                                            }
                                        )

                                    ],

                                    style={
                                        "display": "flex",
                                        "alignItems": "center",
                                        "marginBottom": "28px"
                                    }
                                ),

                                # =========================================
                                # LOGIN BUTTON
                                # =========================================

                                dbc.Button(

                                    [

                                        html.I(
                                            className="bi bi-box-arrow-in-right me-2"
                                        ),

                                        "Sign In"

                                    ],

                                    id="login-submit-btn",

                                    n_clicks=0,

                                    className="w-100 auth-btn",

                                    style={
                                        "height": "56px",
                                        "borderRadius": "16px",
                                        "fontWeight": "700",
                                        "fontSize": "16px",
                                        "background": "linear-gradient(135deg, #2563EB, #7C3AED)",
                                        "border": "none",
                                        "boxShadow": "0 10px 25px rgba(37,99,235,0.25)"
                                    }
                                ),

                                # =========================================
                                # ERROR MESSAGE
                                # =========================================

                                html.Div(
                                    id="login-error-message",
                                    className="mt-3"
                                ),

                                # =========================================
                                # REGISTER LINK
                                # =========================================

                                html.Div(

                                    [

                                        html.Span(
                                            "Don't have an account?",
                                            style={
                                                "color": "#6B7280"
                                            }
                                        ),

                                        dcc.Link(
                                            " Create Account",
                                            href="/register",
                                            style={
                                                "fontWeight": "700",
                                                "textDecoration": "none",
                                                "color": "#2563EB"
                                            }
                                        )

                                    ],

                                    className="text-center mt-4"
                                )

                            ],

                            style={
                                "padding": "46px"
                            }
                        ),

                        className="border-0 auth-card",

                        style={
                            "borderRadius": "32px",
                            "boxShadow": "0 20px 60px rgba(15,23,42,0.12)",
                            "backgroundColor": "white",
                            "width": "100%",
                            "maxWidth": "520px"
                        }
                    )

                ],

                className="login-right-panel",

                style={
                    "flex": "1",
                    "display": "flex",
                    "alignItems": "center",
                    "justifyContent": "center",
                    "padding": "40px",
                    "backgroundColor": "#F8FAFC"
                }
            )

        ],

        className="login-page-wrapper",

        style={
            "display": "flex",
            "minHeight": "100vh",
            "width": "100%"
        }
    )