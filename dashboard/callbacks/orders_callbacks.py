# =====================================================
# dashboard/callbacks/orders_callbacks.py
# =====================================================

from dash import Input, Output
from dashboard.utils.formatting import format_currency


def register_orders_callbacks(app):

    @app.callback(
        Output("drilldown-title", "children"),
        Output("drilldown-metric", "children"),
        Output("drilldown-insight", "children"),
        Input("orders-revenue-chart", "clickData"),
        prevent_initial_call=True
    )
    def revenue_drilldown(click_data):

        if not click_data:
            return (
                "No Selection",
                "$0",
                "Click chart segment"
            )

        month = click_data["points"][0]["x"]
        revenue = click_data["points"][0]["y"]

        return (
            str(month),
            format_currency(revenue),
            f"Revenue generated during {month}"
        )
