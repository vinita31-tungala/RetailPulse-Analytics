# =====================================================
# IMPORTS
# =====================================================

import dash_bootstrap_components as dbc
from dash import html


# =====================================================
# INTERNAL BASE TOAST (REDUCES DUPLICATION)
# =====================================================

def _base_toast(message, header, icon, bg_color):

    return dbc.Toast(

        message if message else "No message provided",

        header=header,

        icon=icon,

        duration=4500,

        dismissable=True,

        is_open=True,

        style={
            "position": "fixed",
            "top": "20px",
            "right": "20px",
            "width": "360px",
            "zIndex": 9999,
            "borderLeft": f"6px solid {bg_color}",
            "boxShadow": "0 10px 25px rgba(0,0,0,0.1)"
        }
    )


# =====================================================
# SUCCESS TOAST
# =====================================================

def success_notification(message):
    return _base_toast(
        message,
        header="Success",
        icon="success",
        bg_color="#10B981"
    )


# =====================================================
# ERROR TOAST
# =====================================================

def error_notification(message):
    return _base_toast(
        message,
        header="Error",
        icon="danger",
        bg_color="#EF4444"
    )


# =====================================================
# WARNING TOAST
# =====================================================

def warning_notification(message):
    return _base_toast(
        message,
        header="Warning",
        icon="warning",
        bg_color="#F59E0B"
    )


# =====================================================
# INFO ALERT (SAFE + DASH COMPATIBLE)
# =====================================================

def create_info_alert(message, title="Info", color="info"):

    return dbc.Alert(

        [

            html.Div(

                [

                    html.Strong(f"{title}: "),

                    str(message) if message is not None else "No data available"

                ]
            )

        ],

        color=color,

        dismissable=True,

        is_open=True,

        className="rounded-3 shadow-sm"
    )