# =====================================================
# IMPORTS
# =====================================================

from datetime import datetime

from dashboard.services.api_service import (
    api_service
)


# =====================================================
# REPORT SERVICE
# =====================================================

class ReportService:

    # =================================================
    # BUILD REPORT METADATA
    # =================================================

    def generate_metadata(

        self,
        report_name,
        generated_by
    ):

        return {

            "report_name": report_name,

            "generated_by": generated_by,

            "generated_at": datetime.utcnow().strftime(
                "%Y-%m-%d %H:%M:%S UTC"
            )
        }

    # =================================================
    # FETCH REPORT DATA
    # =================================================

    def fetch_report_data(

        self,
        endpoint
    ):

        return api_service.get_dataframe(endpoint)

    # =================================================
    # BUILD REPORT RESPONSE
    # =================================================

    def build_report(

        self,
        report_name,
        endpoint,
        generated_by="System"
    ):

        dataframe = self.fetch_report_data(endpoint)

        metadata = self.generate_metadata(

            report_name,
            generated_by
        )

        return {

            "metadata": metadata,

            "dataframe": dataframe
        }


# =====================================================
# INSTANCE
# =====================================================

report_service = ReportService()