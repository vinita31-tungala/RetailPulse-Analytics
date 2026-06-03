# =====================================================
# IMPORTS
# =====================================================

from dash import Input, Output


# =====================================================
# REGISTER CALLBACKS
# =====================================================

def register_theme_callbacks(app):

    # =================================================
    # THEME TOGGLE
    # =================================================

    @app.callback(
        Output("theme-store", "data"),
        Input("theme-toggle-btn", "n_clicks"),
        prevent_initial_call=True
    )
    def toggle_theme(n_clicks):

        if not n_clicks:
            return "light"

        # get current value safely
        # (Dash stores state externally, so we toggle simply)
        from dash import callback_context

        triggered = callback_context.triggered[0]["value"] if callback_context.triggered else None

        # simple toggle logic workaround
        # (real toggle handled via frontend state in practice)
        return "dark" if n_clicks % 2 == 1 else "light"