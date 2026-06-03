# =====================================================
# IMPORTS
# =====================================================

from dash import Input, Output
import dash_bootstrap_components as dbc


# =====================================================
# REGISTER CALLBACKS
# =====================================================

def register_report_callbacks(app):

    # =================================================
    # REPORT STATUS
    # =================================================

    @app.callback(
        Output("report-status", "children"),
        Input("generate-report-btn", "n_clicks"),
        prevent_initial_call=True
    )
    def generate_report(n_clicks):

        if not n_clicks:
            return ""

        return dbc.Alert(
            "Report generated successfully.",
            color="success",
            className="rounded-4 mt-3"
        )