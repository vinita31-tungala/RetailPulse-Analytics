# =====================================================
# dashboard/callbacks/customers_callbacks.py
# =====================================================

from dash import Input, Output
from dashboard.utils.formatting import format_currency


def register_customers_callbacks(app):

    @app.callback(
        Output("customer-drilldown-title", "children"),
        Output("customer-drilldown-metric", "children"),
        Output("customer-drilldown-insight", "children"),
        Input("customers-state-chart", "clickData"),
        prevent_initial_call=True
    )
    def customer_drilldown(click_data):

        if not click_data:
            return (
                "No Selection",
                "$0",
                "Click chart segment"
            )

        state = click_data["points"][0]["x"]
        value = click_data["points"][0]["y"]

        return (
            state,
            str(value),
            f"{state} customer concentration analysis"
        )