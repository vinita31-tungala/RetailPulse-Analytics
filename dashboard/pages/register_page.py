# =====================================================
# IMPORTS
# =====================================================

from dash import html, dcc
import dash_bootstrap_components as dbc


# =====================================================
# LABEL STYLE
# =====================================================

LABEL_STYLE = {

    "fontSize": "14px",

    "color": "#111827",

    "letterSpacing": "0.3px",

    "fontWeight": "700",

    "marginBottom": "8px",

    "display": "block"
}


# =====================================================
# REGISTER PAGE
# =====================================================

def register_page():

    return html.Div(

        [

            dbc.Container(

                dbc.Row(

                    [

                        # =========================================
                        # LEFT SIDE BRANDING PANEL
                        # =========================================

                        dbc.Col(

                            [

                                html.Div(

                                    [

                                        # =================================
                                        # BRANDING
                                        # =================================

                                        html.Div(

                                            [

                                                html.Div(

                                                    html.I(

                                                        className="bi bi-bar-chart-line-fill",

                                                        style={
                                                            "fontSize": "42px",
                                                            "color": "white"
                                                        }
                                                    ),

                                                    style={

                                                        "width": "90px",
                                                        "height": "90px",

                                                        "borderRadius": "28px",

                                                        "background": "rgba(255,255,255,0.16)",

                                                        "display": "flex",
                                                        "alignItems": "center",
                                                        "justifyContent": "center",

                                                        "backdropFilter": "blur(12px)",

                                                        "boxShadow": "0 8px 30px rgba(0,0,0,0.18)",

                                                        "marginBottom": "32px"
                                                    }
                                                ),

                                                html.H1(

                                                    "Retail Analytics Platform",

                                                    className="fw-bold",

                                                    style={
                                                        "color": "white",
                                                        "fontSize": "56px",
                                                        "lineHeight": "1.1",
                                                        "marginBottom": "24px"
                                                    }
                                                ),

                                                html.P(

                                                    "Create intelligent business decisions using real-time retail analytics, AI-driven insights, and enterprise-grade reporting.",

                                                    style={
                                                        "color": "rgba(255,255,255,0.92)",
                                                        "fontSize": "18px",
                                                        "lineHeight": "1.9",
                                                        "maxWidth": "620px"
                                                    }
                                                )

                                            ]
                                        ),

                                        # =================================
                                        # FEATURE BOXES
                                        # =================================

                                        html.Div(

                                            [

                                                dbc.Row(

                                                    [

                                                        # =====================
                                                        # CARD 1
                                                        # =====================

                                                        dbc.Col(

                                                            dbc.Card(

                                                                dbc.CardBody(

                                                                    [

                                                                        html.Div(

                                                                            html.I(
                                                                                className="bi bi-graph-up-arrow",
                                                                                style={
                                                                                    "fontSize": "30px",
                                                                                    "color": "#C4B5FD"
                                                                                }
                                                                            ),

                                                                            style={
                                                                                "marginBottom": "18px"
                                                                            }
                                                                        ),

                                                                        html.H5(
                                                                            "Advanced Insights",
                                                                            className="fw-bold",
                                                                            style={
                                                                                "color": "white",
                                                                                "marginBottom": "14px"
                                                                            }
                                                                        ),

                                                                        html.P(
                                                                            "Track growth trends, predictive analytics, and customer intelligence in real time.",
                                                                            style={
                                                                                "color": "rgba(255,255,255,0.88)",
                                                                                "fontSize": "15px",
                                                                                "lineHeight": "1.8",
                                                                                "marginBottom": "0"
                                                                            }
                                                                        )

                                                                    ]
                                                                ),

                                                                className="border-0 h-100",

                                                                style={

                                                                    "background": "rgba(255,255,255,0.14)",

                                                                    "backdropFilter": "blur(12px)",

                                                                    "borderRadius": "26px",

                                                                    "padding": "12px",

                                                                    "boxShadow": "0 8px 30px rgba(0,0,0,0.14)"
                                                                }
                                                            ),

                                                            md=6,
                                                            className="mb-4"
                                                        ),

                                                        # =====================
                                                        # CARD 2
                                                        # =====================

                                                        dbc.Col(

                                                            dbc.Card(

                                                                dbc.CardBody(

                                                                    [

                                                                        html.Div(

                                                                            html.I(
                                                                                className="bi bi-shield-lock-fill",
                                                                                style={
                                                                                    "fontSize": "30px",
                                                                                    "color": "#93C5FD"
                                                                                }
                                                                            ),

                                                                            style={
                                                                                "marginBottom": "18px"
                                                                            }
                                                                        ),

                                                                        html.H5(
                                                                            "Enterprise Security",
                                                                            className="fw-bold",
                                                                            style={
                                                                                "color": "white",
                                                                                "marginBottom": "14px"
                                                                            }
                                                                        ),

                                                                        html.P(
                                                                            "Secure authentication, encrypted sessions, and protected business data.",
                                                                            style={
                                                                                "color": "rgba(255,255,255,0.88)",
                                                                                "fontSize": "15px",
                                                                                "lineHeight": "1.8",
                                                                                "marginBottom": "0"
                                                                            }
                                                                        )

                                                                    ]
                                                                ),

                                                                className="border-0 h-100",

                                                                style={

                                                                    "background": "rgba(255,255,255,0.14)",

                                                                    "backdropFilter": "blur(12px)",

                                                                    "borderRadius": "26px",

                                                                    "padding": "12px",

                                                                    "boxShadow": "0 8px 30px rgba(0,0,0,0.14)"
                                                                }
                                                            ),

                                                            md=6,
                                                            className="mb-4"
                                                        )

                                                    ]
                                                )

                                            ],

                                            style={
                                                "marginTop": "60px"
                                            }
                                        )

                                    ],

                                    style={
                                        "padding": "70px"
                                    }
                                )

                            ],

                            lg=7,

                            className="d-none d-lg-flex align-items-center",

                            style={

                                "background": "linear-gradient(135deg, #111827 0%, #4338CA 50%, #6D28D9 100%)",

                                "minHeight": "100vh"
                            }
                        ),

                        # =========================================
                        # RIGHT SIDE REGISTER FORM
                        # =========================================

                        dbc.Col(

                            [

                                html.Div(

                                    [

                                        dbc.Card(

                                            dbc.CardBody(

                                                [

                                                    # =====================
                                                    # HEADER
                                                    # =====================

                                                    html.Div(

                                                        [

                                                            html.H2(

                                                                "Create Account",

                                                                className="fw-bold",

                                                                style={
                                                                    "fontSize": "42px",
                                                                    "color": "#111827",
                                                                    "marginBottom": "10px"
                                                                }
                                                            ),

                                                            html.P(

                                                                "Start building your analytics workspace.",

                                                                style={
                                                                    "color": "#6B7280",
                                                                    "fontSize": "16px",
                                                                    "marginBottom": "0"
                                                                }
                                                            )

                                                        ],

                                                        className="mb-5"
                                                    ),

                                                    # =====================
                                                    # NAME ROW
                                                    # =====================

                                                    dbc.Row(

                                                        [

                                                            dbc.Col(

                                                                [

                                                                    html.Label(
                                                                        "First Name",
                                                                        style=LABEL_STYLE
                                                                    ),

                                                                    dbc.Input(

                                                                        id="register-first-name",

                                                                        placeholder="Enter first name",

                                                                        className="auth-input"
                                                                    )

                                                                ],

                                                                md=6,
                                                                className="mb-4"
                                                            ),

                                                            dbc.Col(

                                                                [

                                                                    html.Label(
                                                                        "Last Name",
                                                                        style=LABEL_STYLE
                                                                    ),

                                                                    dbc.Input(

                                                                        id="register-last-name",

                                                                        placeholder="Enter last name",

                                                                        className="auth-input"
                                                                    )

                                                                ],

                                                                md=6,
                                                                className="mb-4"
                                                            )

                                                        ]
                                                    ),

                                                    # =====================
                                                    # EMAIL
                                                    # =====================

                                                    html.Label(
                                                        "Business Email",
                                                        style=LABEL_STYLE
                                                    ),

                                                    dbc.Input(

                                                        id="register-email",

                                                        type="email",

                                                        placeholder="name@company.com",

                                                        className="auth-input mb-4"
                                                    ),

                                                    # =====================
                                                    # PASSWORD
                                                    # =====================

                                                    html.Label(
                                                        "Password",
                                                        style=LABEL_STYLE
                                                    ),

                                                    dbc.Input(

                                                        id="register-password",

                                                        type="password",

                                                        placeholder="Create secure password",

                                                        className="auth-input mb-2"
                                                    ),

                                                    html.Small(

                                                        "Minimum 6 characters, including uppercase, lowercase, number, and special character.",

                                                        style={
                                                            "color": "#6B7280",
                                                            "display": "block",
                                                            "marginBottom": "22px",
                                                            "lineHeight": "1.6"
                                                        }
                                                    ),

                                                    # =====================
                                                    # CONFIRM PASSWORD
                                                    # =====================

                                                    html.Label(
                                                        "Confirm Password",
                                                        style=LABEL_STYLE
                                                    ),

                                                    dbc.Input(

                                                        id="register-confirm-password",

                                                        type="password",

                                                        placeholder="Confirm password",

                                                        className="auth-input mb-4"
                                                    ),

                                                    # =====================
                                                    # TERMS
                                                    # =====================

                                                    html.Div(

                                                        [

                                                            dbc.Checkbox(
                                                                id="terms-checkbox",
                                                                className="me-2 mt-1"
                                                            ),

                                                            html.Span(

                                                                [

                                                                    "I agree to the ",

                                                                    html.A(
                                                                        "Terms",
                                                                        href="#",
                                                                        style={
                                                                            "fontWeight": "700",
                                                                            "textDecoration": "none"
                                                                        }
                                                                    ),

                                                                    " and ",

                                                                    html.A(
                                                                        "Privacy Policy",
                                                                        href="#",
                                                                        style={
                                                                            "fontWeight": "700",
                                                                            "textDecoration": "none"
                                                                        }
                                                                    )

                                                                ],

                                                                style={
                                                                    "fontSize": "14px",
                                                                    "color": "#4B5563",
                                                                    "lineHeight": "1.7"
                                                                }
                                                            )

                                                        ],

                                                        style={
                                                            "display": "flex",
                                                            "alignItems": "flex-start",
                                                            "marginBottom": "28px"
                                                        }
                                                    ),

                                                    # =====================
                                                    # BUTTON
                                                    # =====================

                                                    dbc.Button(

                                                        [

                                                            html.I(
                                                                className="bi bi-person-plus-fill me-2"
                                                            ),

                                                            "Create Enterprise Account"

                                                        ],

                                                        id="register-submit-btn",

                                                        className="w-100 rounded-4 fw-bold",

                                                        style={

                                                            "height": "60px",

                                                            "background": "linear-gradient(135deg, #4F46E5, #7C3AED)",

                                                            "border": "none",

                                                            "fontSize": "16px",

                                                            "boxShadow": "0 10px 24px rgba(79,70,229,0.28)"
                                                        }
                                                    ),

                                                    # =====================
                                                    # ERROR MESSAGE
                                                    # =====================

                                                    html.Div(

                                                        id="register-error-message",

                                                        className="mt-4"
                                                    ),

                                                    # =====================
                                                    # FOOTER
                                                    # =====================

                                                    html.Div(

                                                        [

                                                            html.Span(
                                                                "Already have an account?",
                                                                style={
                                                                    "color": "#6B7280"
                                                                }
                                                            ),

                                                            dcc.Link(

                                                                " Sign In",

                                                                href="/login",

                                                                style={
                                                                    "fontWeight": "700",
                                                                    "textDecoration": "none"
                                                                }
                                                            )

                                                        ],

                                                        className="text-center mt-4"
                                                    )

                                                ],

                                                style={
                                                    "padding": "55px"
                                                }
                                            ),

                                            className="border-0 shadow-lg rounded-5",

                                            style={
                                                "maxWidth": "560px",
                                                "width": "100%",
                                                "backgroundColor": "white"
                                            }
                                        )

                                    ],

                                    className="d-flex justify-content-center align-items-center",

                                    style={
                                        "minHeight": "100vh",
                                        "padding": "40px"
                                    }
                                )

                            ],

                            lg=5,

                            style={
                                "backgroundColor": "#F9FAFB"
                            }
                        )

                    ],

                    className="g-0"
                ),

                fluid=True
            )

        ],

        style={
            "overflowX": "hidden"
        }
    )