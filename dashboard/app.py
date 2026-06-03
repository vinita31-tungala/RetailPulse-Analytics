# =====================================================
# RETAIL ANALYTICS PLATFORM
# STEP-1 DYNAMIC FILTERING + STEP-2 DRILLDOWN VERSION
# FINAL UPDATED APP.PY
# =====================================================

# =====================================================
# IMPORTS
# =====================================================

import threading
import time

import dash
import dash_bootstrap_components as dbc

from dash import (
    html,
    dcc,
    Input,
    Output,
    State
)

# =====================================================
# CONFIG
# =====================================================

from dashboard.config import (
    APP_TITLE,
    SIDEBAR_WIDTH
)

# =====================================================
# PRECOMPUTATION ENGINE
# =====================================================

from dashboard.utils.precompute import (
    run_precomputations
)

# =====================================================
# LOADERS
# =====================================================

from dashboard.components.loaders import (
    create_dashboard_skeleton,
    create_inline_loader
)

# =====================================================
# FILTER COMPONENT
# =====================================================

from dashboard.components.filters import (
    create_filters
)

# =====================================================
# STEP-2 DETAIL MODAL IMPORT
# =====================================================

from dashboard.components.detail_modal import (
    create_detail_modal
)

# =====================================================
# IMPORT PAGES
# =====================================================

from dashboard.pages.dashboard_page import dashboard_page
from dashboard.pages.customers_page import customers_page
from dashboard.pages.orders_page import orders_page
from dashboard.pages.products_page import products_page
from dashboard.pages.insights_page import insights_page
from dashboard.pages.reports_page import reports_page
from dashboard.pages.settings_page import settings_page
from dashboard.pages.login_page import login_page
from dashboard.pages.register_page import register_page
from dashboard.pages.profile_page import profile_page

# =====================================================
# IMPORT CALLBACKS
# =====================================================

from dashboard.callbacks.auth_callbacks import (
    register_auth_callbacks
)

from dashboard.callbacks.dashboard_callbacks import (
    register_dashboard_callbacks
)

from dashboard.callbacks.filter_callbacks import (
    register_filter_callbacks
)





# =====================================================
# PRECOMPUTE ANALYTICS AT STARTUP
# =====================================================

print("\n===================================")
print("INITIALIZING RETAIL ANALYTICS")
print("===================================\n")

run_precomputations()

print("\n===================================")
print("CACHE READY")
print("===================================\n")

# =====================================================
# OPTIONAL AUTO REFRESH THREAD
# =====================================================

AUTO_REFRESH_ENABLED = False

AUTO_REFRESH_INTERVAL = 900


def background_cache_refresh():

    while True:

        try:

            print("\nRefreshing analytics cache...\n")

            run_precomputations()

            print("\nAnalytics cache refreshed.\n")

        except Exception as e:

            print(f"\nCACHE REFRESH FAILED: {e}\n")

        time.sleep(AUTO_REFRESH_INTERVAL)


if AUTO_REFRESH_ENABLED:

    refresh_thread = threading.Thread(
        target=background_cache_refresh,
        daemon=True
    )

    refresh_thread.start()

# =====================================================
# APP INIT
# =====================================================

app = dash.Dash(

    __name__,

    suppress_callback_exceptions=True,

    title=APP_TITLE,

    update_title="Loading Analytics...",

    external_stylesheets=[

        dbc.themes.FLATLY,

        "https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.css"
    ]
)

server = app.server

# =====================================================
# REGISTER CALLBACKS
# =====================================================

register_auth_callbacks(app)

register_dashboard_callbacks(app)

register_filter_callbacks(app)

# =====================================================
# STEP-2 REGISTER INTERACTION CALLBACKS
# =====================================================


# =====================================================
# SIDEBAR NAV ITEM
# =====================================================

def nav_item(icon, label, href):

    return dbc.NavLink(

        [

            html.I(
                className=f"{icon} me-3"
            ),

            html.Span(label)

        ],

        href=href,

        active="exact",

        className="sidebar-link",

        style={
            "padding": "14px 18px",
            "borderRadius": "14px",
            "marginBottom": "8px",
            "fontWeight": "500"
        }
    )

# =====================================================
# SIDEBAR
# =====================================================

sidebar = html.Div(

    [

        # =============================================
        # BRAND
        # =============================================

        html.Div(

            [

                html.H2(

                    "Retail Analytics",

                    className="fw-bold",

                    style={
                        "color": "white",
                        "marginBottom": "4px"
                    }
                ),

                html.P(

                    "Business Intelligence Platform",

                    style={
                        "color": "#9CA3AF",
                        "fontSize": "14px",
                        "marginBottom": "32px"
                    }
                )

            ]
        ),

        # =============================================
        # NAVIGATION
        # =============================================

        dbc.Nav(

            [

                nav_item(
                    "bi bi-speedometer2",
                    "Dashboard",
                    "/"
                ),

                nav_item(
                    "bi bi-people-fill",
                    "Customers",
                    "/customers"
                ),

                nav_item(
                    "bi bi-cart-fill",
                    "Orders",
                    "/orders"
                ),

                nav_item(
                    "bi bi-box-seam-fill",
                    "Products",
                    "/products"
                ),

                nav_item(
                    "bi bi-graph-up-arrow",
                    "Insights",
                    "/insights"
                ),

                nav_item(
                    "bi bi-file-earmark-bar-graph-fill",
                    "Reports",
                    "/reports"
                ),

                nav_item(
                    "bi bi-person-circle",
                    "Profile",
                    "/profile"
                ),

                nav_item(
                    "bi bi-gear-fill",
                    "Settings",
                    "/settings"
                )

            ],

            vertical=True,
            pills=True
        ),

        # =============================================
        # SIDEBAR FOOTER
        # =============================================

        html.Div(

            [

                html.Div(

                    [

                        html.Div(

                            [

                                dbc.Spinner(
                                    size="sm",
                                    color="success"
                                ),

                                html.Span(
                                    "Analytics Engine Online",
                                    style={
                                        "marginLeft": "10px",
                                        "fontSize": "14px",
                                        "color": "#D1D5DB"
                                    }
                                )

                            ],

                            style={
                                "display": "flex",
                                "alignItems": "center"
                            }
                        )

                    ],

                    style={
                        "padding": "14px",
                        "background": "rgba(255,255,255,0.06)",
                        "borderRadius": "14px",
                        "marginBottom": "18px"
                    }
                ),

                dbc.Button(

                    [

                        html.I(
                            className="bi bi-box-arrow-left me-2"
                        ),

                        "Logout"

                    ],

                    id="sidebar-logout-btn",

                    color="danger",

                    className="w-100 rounded-4"
                )

            ],

            style={
                "marginTop": "auto",
                "paddingTop": "24px"
            }
        )

    ],

    id="sidebar"
)

# =====================================================
# TOPBAR
# =====================================================

topbar = html.Div(

    [

        html.Div(

            [

                html.Div(

                    [

                        html.H3(

                            id="topbar-title",

                            children="Dashboard",

                            className="fw-bold mb-0",

                            style={
                                "color": "#111827"
                            }
                        ),

                        html.P(

                            id="topbar-subtitle",

                            children="Retail Intelligence Overview",

                            className="mb-0",

                            style={
                                "fontSize": "13px",
                                "color": "#6B7280"
                            }
                        )

                    ]
                ),

                html.Div(

                    [

                        create_inline_loader(
                            "Analytics Engine Ready"
                        )

                    ]
                )

            ],

            style={
                "display": "flex",
                "justifyContent": "space-between",
                "alignItems": "center",
                "flexWrap": "wrap"
            }
        )

    ],

    id="topbar"
)

# =====================================================
# MAIN CONTENT
# =====================================================

content = html.Div(

    [

        topbar,

        html.Div(

            create_filters(),

            style={
                "padding": "20px 20px 0px 20px"
            }
        ),

        dcc.Loading(

            id="global-page-loader",

            type="circle",

            color="#2563EB",

            fullscreen=False,

            delay_show=300,

            children=html.Div(

                id="page-content",

                children=create_dashboard_skeleton(),

                style={
                    "padding": "20px"
                }
            )
        )

    ],

    id="main-content"
)

# =====================================================
# APP LAYOUT
# =====================================================

app.layout = html.Div(

    [

        dcc.Location(id="url"),

        # =============================================
        # GLOBAL LOADING STORE
        # =============================================

        dcc.Store(

            id="page-loading-store",

            storage_type="memory",

            data={
                "loading": False
            }
        ),

        # =============================================
        # AUTH STORE
        # =============================================

        dcc.Store(

            id="auth-store",

            storage_type="session",

            data={
                "authenticated": False
            }
        ),

        # =============================================
        # THEME STORE
        # =============================================

        dcc.Store(

            id="theme-store",

            storage_type="local",

            data="light"
        ),

        # =============================================
        # GLOBAL FILTER STORE
        # =============================================

        dcc.Store(

            id="global-filter-store",

            storage_type="session",

            data={
                "year": 2018,
                "payment_type": "all",
                "revenue_range": [0, 1000000]
            }
        ),

        # =============================================
        # FILTERED KPI STORE
        # =============================================

        dcc.Store(

            id="filtered-kpi-store",

            storage_type="memory",

            data={}
        ),

        # =============================================
        # STEP-2 DRILLDOWN STORE
        # =============================================

        dcc.Store(

            id="drilldown-store",

            storage_type="memory",

            data={}
        ),

        sidebar,

        content,

        # =============================================
        # GLOBAL DETAIL MODAL
        # =============================================

        create_detail_modal()

    ]
)

# =====================================================
# AUTH ROUTING
# =====================================================

@app.callback(

    Output("url", "pathname"),

    Input("auth-store", "data"),

    prevent_initial_call=True
)
def handle_auth_routing(auth_data):

    auth_data = auth_data or {}

    if auth_data.get(
        "authenticated",
        False
    ):

        return "/"

    return "/login"

# =====================================================
# SAFE PAGE RENDERER
# =====================================================

def render_layout(page):

    if callable(page):
        return page()

    return page

# =====================================================
# ROUTING
# =====================================================

@app.callback(

    Output("page-content", "children"),

    Output("topbar-title", "children"),

    Input("url", "pathname"),

    State("auth-store", "data")
)
def render_page(pathname, auth_data):

    auth_data = auth_data or {}

    logged_in = auth_data.get(
        "authenticated",
        False
    )

    # =================================================
    # PUBLIC ROUTES
    # =================================================

    if pathname == "/login":

        return render_layout(login_page), "Login"

    if pathname == "/register":

        return render_layout(register_page), "Register"

    # =================================================
    # REQUIRE LOGIN
    # =================================================

    if not logged_in:

        return (
            render_layout(login_page),
            "Login Required"
        )

    # =================================================
    # ROUTES
    # =================================================

    try:

        routes = {

            "/": (
                dashboard_page,
                "Dashboard"
            ),

            "/customers": (
                customers_page,
                "Customers"
            ),

            "/orders": (
                orders_page,
                "Orders"
            ),

            "/products": (
                products_page,
                "Products"
            ),

            "/insights": (
                insights_page,
                "Insights"
            ),

            "/reports": (
                reports_page,
                "Reports"
            ),

            "/settings": (
                settings_page,
                "Settings"
            ),

            "/profile": (
                profile_page,
                "Profile"
            )
        }

        page, title = routes.get(

            pathname,

            (
                dashboard_page,
                "Dashboard"
            )
        )

        return (
            render_layout(page),
            title
        )

    except Exception as e:

        return (

            dbc.Alert(

                [

                    html.H4(
                        "Page Rendering Failed",
                        className="alert-heading"
                    ),

                    html.Hr(),

                    html.P(str(e))

                ],

                color="danger",

                className="m-4 rounded-4"
            ),

            "Error"
        )

# =====================================================
# SIDEBAR VISIBILITY
# =====================================================

@app.callback(

    Output("sidebar", "style"),

    Input("auth-store", "data")
)
def toggle_sidebar(auth_data):

    auth_data = auth_data or {}

    if not auth_data.get(
        "authenticated",
        False
    ):

        return {
            "display": "none"
        }

    return {

        "position": "fixed",

        "top": "0",
        "left": "0",

        "width": SIDEBAR_WIDTH,

        "height": "100vh",

        "background": "#111827",

        "padding": "24px",

        "display": "flex",

        "flexDirection": "column",

        "overflowY": "auto",

        "zIndex": "1000",

        "boxShadow": "4px 0 18px rgba(0,0,0,0.08)"
    }

# =====================================================
# MAIN CONTENT STYLE
# =====================================================

@app.callback(

    Output("main-content", "style"),

    Input("auth-store", "data")
)
def update_content_style(auth_data):

    auth_data = auth_data or {}

    if not auth_data.get(
        "authenticated",
        False
    ):

        return {

            "marginLeft": "0",

            "width": "100%",

            "backgroundColor": "#F3F4F6",

            "minHeight": "100vh"
        }

    return {

        "marginLeft": SIDEBAR_WIDTH,

        "width": f"calc(100% - {SIDEBAR_WIDTH})",

        "backgroundColor": "#F3F4F6",

        "minHeight": "100vh",

        "transition": "all 0.3s ease"
    }

# =====================================================
# TOPBAR VISIBILITY
# =====================================================

@app.callback(

    Output("topbar", "style"),

    Input("auth-store", "data")
)
def toggle_topbar(auth_data):

    auth_data = auth_data or {}

    if not auth_data.get(
        "authenticated",
        False
    ):

        return {
            "display": "none"
        }

    return {

        "padding": "20px 28px",

        "backgroundColor": "white",

        "borderBottom": "1px solid #E5E7EB",

        "position": "sticky",

        "top": "0",

        "zIndex": "999",

        "boxShadow": "0 2px 10px rgba(0,0,0,0.03)"
    }

# =====================================================
# PASSWORD TOGGLE
# =====================================================

@app.callback(

    Output("login-password", "type"),

    Input("toggle-login-password", "n_clicks"),

    State("login-password", "type"),

    prevent_initial_call=True
)
def toggle_password(n, current_type):

    if current_type == "password":
        return "text"

    return "password"

# =====================================================
# RUN
# =====================================================

if __name__ == "__main__":

    app.run(

        debug=True,

        use_reloader=False,

        host="127.0.0.1",

        port=8050
    )