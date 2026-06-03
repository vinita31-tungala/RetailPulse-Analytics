# =====================================================
# IMPORTS
# =====================================================

from dash import Input, Output, dcc
import pandas as pd

from dashboard.utils.api import fetch_dataframe


# =====================================================
# REGISTER CALLBACKS (IMPORTANT FIX)
# =====================================================

def register_export_callbacks(app):

    # =================================================
    # EXPORT REVENUE CSV
    # =================================================

    @app.callback(
        Output("download-revenue-csv", "data"),
        Input("download-revenue-btn", "n_clicks"),
        prevent_initial_call=True
    )
    def export_revenue_csv(n_clicks):

        df = fetch_dataframe("monthly-revenue")

        # SAFE FALLBACK
        if df is None or df.empty:
            df = pd.DataFrame({"message": ["No data available"]})

        return dcc.send_data_frame(
            df.to_csv,
            "revenue_report.csv",
            index=False
        )