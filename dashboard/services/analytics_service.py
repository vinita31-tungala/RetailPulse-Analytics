# =====================================================
# IMPORTS
# =====================================================

import pandas as pd

from dashboard.services.api_service import (
    api_service
)


# =====================================================
# ANALYTICS SERVICE
# =====================================================

class AnalyticsService:

    # =================================================
    # KPI METRICS
    # =================================================

    def get_kpis(self):

        return api_service.get("kpis")

    # =================================================
    # REVENUE TREND
    # =================================================

    def get_monthly_revenue(self):

        return api_service.get_dataframe(
            "monthly-revenue"
        )

    # =================================================
    # PAYMENT ANALYTICS
    # =================================================

    def get_payment_analysis(self):

        return api_service.get_dataframe(
            "payment-analysis"
        )

    # =================================================
    # STATE REVENUE
    # =================================================

    def get_state_revenue(self):

        return api_service.get_dataframe(
            "revenue-by-state"
        )

    # =================================================
    # TOP PRODUCTS
    # =================================================

    def get_top_products(self):

        return api_service.get_dataframe(
            "top-products"
        )

    # =================================================
    # FILTER DATAFRAME
    # =================================================

    def filter_dataframe(

        self,
        dataframe,
        column,
        value
    ):

        if dataframe.empty:

            return dataframe

        if column not in dataframe.columns:

            return dataframe

        return dataframe[
            dataframe[column] == value
        ]

    # =================================================
    # SAFE EMPTY DATAFRAME
    # =================================================

    def ensure_dataframe(

        self,
        dataframe,
        columns
    ):

        if dataframe.empty:

            empty_data = {

                column: ["No Data"]

                for column in columns
            }

            return pd.DataFrame(empty_data)

        return dataframe


# =====================================================
# INSTANCE
# =====================================================

analytics_service = AnalyticsService()