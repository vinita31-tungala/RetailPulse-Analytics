# =====================================================
# dashboard/pages/settings_page.py
# FINAL PROFESSIONAL RESPONSIVE VERSION
# =====================================================

import dash_bootstrap_components as dbc

from dash import html, dcc


# =====================================================
# SETTINGS CARD COMPONENT
# =====================================================

def settings_card(title, icon, color, children):

    return dbc.Card(

        dbc.CardBody(

            [

                html.Div(

                    [

                        html.Div(

                            html.I(

                                className=icon,

                                style={
                                    "fontSize": "22px",
                                    "color": "white"
                                }
                            ),

                            style={
                                "background": color,
                                "width": "50px",
                                "height": "50px",
                                "display": "flex",
                                "alignItems": "center",
                                "justifyContent": "center",
                                "borderRadius": "14px",
                                "flexShrink": "0"
                            }
                        ),

                        html.Div(

                            [

                                html.H4(
                                    title,
                                    className="fw-bold mb-1"
                                ),

                                html.P(
                                    "Manage and configure system preferences",
                                    className="text-muted mb-0",
                                    style={
                                        "fontSize": "13px"
                                    }
                                )

                            ],

                            style={
                                "marginLeft": "14px"
                            }
                        )

                    ],

                    style={
                        "display": "flex",
                        "alignItems": "center",
                        "marginBottom": "24px"
                    }
                ),

                html.Div(children)

            ]
        ),

        className="border-0 shadow-sm rounded-4 h-100"
    )


# =====================================================
# HERO SECTION
# =====================================================

def page_header():

    return html.Div(

        [

            dbc.Row(

                [

                    dbc.Col(

                        [

                            html.Div(

                                [

                                    html.Div(

                                        html.I(

                                            className="bi bi-sliders",

                                            style={
                                                "fontSize": "42px",
                                                "color": "white"
                                            }
                                        ),

                                        style={
                                            "width": "78px",
                                            "height": "78px",
                                            "borderRadius": "22px",
                                            "background": "rgba(255,255,255,0.16)",
                                            "display": "flex",
                                            "alignItems": "center",
                                            "justifyContent": "center",
                                            "marginRight": "20px"
                                        }
                                    ),

                                    html.Div(

                                        [

                                            html.H1(

                                                "System Settings",

                                                className="fw-bold text-white mb-2",

                                                style={
                                                    "fontSize": "clamp(28px, 4vw, 42px)"
                                                }
                                            ),

                                            html.P(

                                                "Configure dashboard appearance, exports, alerts, and administrator preferences.",

                                                className="text-light mb-0",

                                                style={
                                                    "fontSize": "16px",
                                                    "opacity": "0.92",
                                                    "lineHeight": "1.7"
                                                }
                                            )

                                        ]
                                    )

                                ],

                                style={
                                    "display": "flex",
                                    "alignItems": "center",
                                    "flexWrap": "wrap"
                                }
                            )

                        ],

                        lg=8,
                        md=12
                    ),

                    dbc.Col(

                        [

                            dbc.Button(

                                [

                                    html.I(
                                        className="bi bi-gear-fill me-2"
                                    ),

                                    "Apply Settings"

                                ],

                                color="light",

                                style={
                                    "borderRadius": "14px",
                                    "padding": "12px 22px",
                                    "fontWeight": "700"
                                }
                            )

                        ],

                        lg=4,
                        md=12,

                        style={
                            "display": "flex",
                            "justifyContent": "flex-end",
                            "alignItems": "center"
                        }
                    )

                ],

                className="g-3 align-items-center"
            )

        ],

        style={
            "background": "linear-gradient(135deg, #2563EB, #7C3AED)",
            "padding": "40px",
            "borderRadius": "28px",
            "marginBottom": "28px",
            "boxShadow": "0 15px 40px rgba(37,99,235,0.20)"
        }
    )


# =====================================================
# PAGE
# =====================================================

def settings_page():

    return html.Div(

        [

            # =================================================
            # STORE
            # =================================================

            dcc.Store(

                id="settings-store",

                storage_type="local",

                data={

                    "theme": "light",

                    "density": "comfortable",

                    "notifications": [
                        "email",
                        "weekly"
                    ],

                    "export_format": "csv"
                }
            ),

            # =================================================
            # HERO
            # =================================================

            page_header(),

            # =================================================
            # SETTINGS GRID
            # =================================================

            dbc.Row(

                [

                    # =============================================
                    # APPEARANCE
                    # =============================================

                    dbc.Col(

                        [

                            settings_card(

                                "Appearance",

                                "bi bi-palette-fill",

                                "#2563EB",

                                [

                                    html.Label(
                                        "Theme",
                                        className="fw-semibold mb-2"
                                    ),

                                    dbc.Select(

                                        id="theme-select",

                                        options=[
                                            {
                                                "label": "Light",
                                                "value": "light"
                                            },
                                            {
                                                "label": "Dark",
                                                "value": "dark"
                                            }
                                        ],

                                        value="light",

                                        className="mb-4"
                                    ),

                                    html.Label(
                                        "Density",
                                        className="fw-semibold mb-2"
                                    ),

                                    dbc.Select(

                                        id="density-select",

                                        options=[

                                            {
                                                "label": "Compact",
                                                "value": "compact"
                                            },

                                            {
                                                "label": "Comfortable",
                                                "value": "comfortable"
                                            },

                                            {
                                                "label": "Expanded",
                                                "value": "expanded"
                                            }

                                        ],

                                        value="comfortable",

                                        className="mb-4"
                                    ),

                                    html.Label(
                                        "Animation Speed",
                                        className="fw-semibold mb-3"
                                    ),

                                    dcc.Slider(

                                        id="animation-slider",

                                        min=1,
                                        max=10,
                                        step=1,
                                        value=5,

                                        tooltip={
                                            "placement": "bottom",
                                            "always_visible": True
                                        }
                                    ),

                                    dbc.Button(

                                        [

                                            html.I(
                                                className="bi bi-check-circle-fill me-2"
                                            ),

                                            "Save Appearance"

                                        ],

                                        id="save-appearance-btn",

                                        color="primary",

                                        className="w-100 mt-4 rounded-3",

                                        style={
                                            "height": "48px",
                                            "fontWeight": "600"
                                        }
                                    ),

                                    html.Div(
                                        id="appearance-save-message",
                                        className="mt-3"
                                    )

                                ]

                            )

                        ],

                        xl=6,
                        lg=6,
                        md=12,

                        className="mb-4"
                    ),

                    # =============================================
                    # NOTIFICATIONS
                    # =============================================

                    dbc.Col(

                        [

                            settings_card(

                                "Notifications",

                                "bi bi-bell-fill",

                                "#F59E0B",

                                [

                                    html.Label(
                                        "Alert Preferences",
                                        className="fw-semibold mb-3"
                                    ),

                                    dbc.Checklist(

                                        id="notification-switches",

                                        options=[

                                            {
                                                "label": " Email Alerts",
                                                "value": "email"
                                            },

                                            {
                                                "label": " Weekly Reports",
                                                "value": "weekly"
                                            },

                                            {
                                                "label": " Order Updates",
                                                "value": "orders"
                                            },

                                            {
                                                "label": " Inventory Alerts",
                                                "value": "inventory"
                                            }

                                        ],

                                        value=[
                                            "email",
                                            "weekly"
                                        ],

                                        switch=True,

                                        className="mb-4"
                                    ),

                                    html.Label(
                                        "Alert Frequency",
                                        className="fw-semibold mb-2"
                                    ),

                                    dbc.Select(

                                        id="alert-frequency",

                                        options=[

                                            {
                                                "label": "Realtime",
                                                "value": "realtime"
                                            },

                                            {
                                                "label": "Hourly",
                                                "value": "hourly"
                                            },

                                            {
                                                "label": "Daily",
                                                "value": "daily"
                                            }

                                        ],

                                        value="realtime"
                                    ),

                                    dbc.Button(

                                        [

                                            html.I(
                                                className="bi bi-bell-fill me-2"
                                            ),

                                            "Save Notifications"

                                        ],

                                        id="save-notifications-btn",

                                        color="warning",

                                        className="w-100 mt-4 rounded-3",

                                        style={
                                            "height": "48px",
                                            "fontWeight": "600"
                                        }
                                    ),

                                    html.Div(
                                        id="notification-save-message",
                                        className="mt-3"
                                    )

                                ]

                            )

                        ],

                        xl=6,
                        lg=6,
                        md=12,

                        className="mb-4"
                    )

                ],

                className="g-4"
            ),

            # =================================================
            # SECOND ROW
            # =================================================

            dbc.Row(

                [

                    # =============================================
                    # EXPORT SETTINGS
                    # =============================================

                    dbc.Col(

                        [

                            settings_card(

                                "Export Settings",

                                "bi bi-download",

                                "#10B981",

                                [

                                    html.Label(
                                        "Export Format",
                                        className="fw-semibold mb-2"
                                    ),

                                    dbc.Select(

                                        id="export-format",

                                        options=[

                                            {
                                                "label": "CSV",
                                                "value": "csv"
                                            },

                                            {
                                                "label": "Excel",
                                                "value": "xlsx"
                                            },

                                            {
                                                "label": "PDF",
                                                "value": "pdf"
                                            }

                                        ],

                                        value="csv",

                                        className="mb-4"
                                    ),

                                    html.Label(
                                        "Export Schedule",
                                        className="fw-semibold mb-2"
                                    ),

                                    dbc.Select(

                                        id="export-schedule",

                                        options=[

                                            {
                                                "label": "Daily",
                                                "value": "daily"
                                            },

                                            {
                                                "label": "Weekly",
                                                "value": "weekly"
                                            },

                                            {
                                                "label": "Monthly",
                                                "value": "monthly"
                                            }

                                        ],

                                        value="weekly",

                                        className="mb-4"
                                    ),

                                    dbc.Checklist(

                                        options=[

                                            {
                                                "label": " Include Charts",
                                                "value": "charts"
                                            },

                                            {
                                                "label": " Email Reports",
                                                "value": "email"
                                            }

                                        ],

                                        value=["charts"],

                                        switch=True
                                    ),

                                    dbc.Button(

                                        [

                                            html.I(
                                                className="bi bi-download me-2"
                                            ),

                                            "Save Export Settings"

                                        ],

                                        id="save-export-btn",

                                        color="success",

                                        className="w-100 mt-4 rounded-3",

                                        style={
                                            "height": "48px",
                                            "fontWeight": "600"
                                        }
                                    ),

                                    html.Div(
                                        id="export-save-message",
                                        className="mt-3"
                                    )

                                ]

                            )

                        ],

                        xl=7,
                        lg=7,
                        md=12,

                        className="mb-4"
                    ),

                    # =============================================
                    # ADMIN PROFILE
                    # =============================================

                    dbc.Col(

                        [

                            settings_card(

                                "Administrator",

                                "bi bi-person-fill",

                                "#7C3AED",

                                [

                                    html.Div(

                                        [

                                            html.Div(

                                                html.I(

                                                    className="bi bi-person-circle",

                                                    style={
                                                        "fontSize": "80px",
                                                        "color": "#7C3AED"
                                                    }
                                                ),

                                                style={
                                                    "marginBottom": "20px"
                                                }
                                            ),

                                            html.H4(
                                                "Admin",
                                                className="fw-bold"
                                            ),

                                            html.P(
                                                "System Controller",
                                                className="text-muted mb-3"
                                            ),

                                            dbc.Badge(
                                                "ACTIVE",
                                                color="success",
                                                className="px-3 py-2 rounded-pill"
                                            ),

                                            html.Hr(),

                                            html.Div(

                                                [

                                                    html.Div(

                                                        [

                                                            html.P(
                                                                "Role",
                                                                className="text-muted mb-1"
                                                            ),

                                                            html.H6(
                                                                "Super Administrator"
                                                            )

                                                        ],

                                                        className="mb-3"
                                                    ),

                                                    html.Div(

                                                        [

                                                            html.P(
                                                                "Access",
                                                                className="text-muted mb-1"
                                                            ),

                                                            html.H6(
                                                                "Full System Access"
                                                            )

                                                        ]

                                                    )

                                                ]

                                            )

                                        ],

                                        style={
                                            "textAlign": "center"
                                        }
                                    )

                                ]

                            )

                        ],

                        xl=5,
                        lg=5,
                        md=12,

                        className="mb-4"
                    )

                ],

                className="g-4"
            )

        ],

        className="page-container",

        style={
            "padding": "28px",
            "backgroundColor": "#F3F4F6",
            "minHeight": "100vh"
        }
    )