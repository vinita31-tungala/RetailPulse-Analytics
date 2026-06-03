# =====================================================
# dashboard/callbacks/products_callbacks.py
# =====================================================

from dash import Input, Output
from dashboard.utils.formatting import format_currency


def register_products_callbacks(app):

    @app.callback(
        Output("product-drilldown-title", "children"),
        Output("product-drilldown-metric", "children"),
        Output("product-drilldown-insight", "children"),
        Input("products-sales-chart", "clickData"),
        prevent_initial_call=True
    )
    def product_drilldown(click_data):

        if not click_data:
            return (
                "No Selection",
                "$0",
                "Click chart segment"
            )

        product = click_data["points"][0]["x"]
        sales = click_data["points"][0]["y"]

        return (
            product,
            format_currency(sales),
            f"{product} sales performance analysis"
        )