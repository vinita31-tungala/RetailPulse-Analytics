# =====================================================
# IMPORTS
# =====================================================

import io
import pandas as pd


# =====================================================
# EXPORT SERVICE
# =====================================================

class ExportService:

    # =================================================
    # EXPORT CSV
    # =================================================

    def export_csv(

        self,
        dataframe
    ):

        output = io.StringIO()

        dataframe.to_csv(

            output,

            index=False
        )

        return output.getvalue()

    # =================================================
    # EXPORT EXCEL
    # =================================================

    def export_excel(

        self,
        dataframe
    ):

        output = io.BytesIO()

        with pd.ExcelWriter(

            output,

            engine="openpyxl"
        ) as writer:

            dataframe.to_excel(

                writer,

                index=False,

                sheet_name="Report"
            )

        output.seek(0)

        return output.read()

    # =================================================
    # EXPORT JSON
    # =================================================

    def export_json(

        self,
        dataframe
    ):

        return dataframe.to_json(

            orient="records",

            indent=4
        )


# =====================================================
# INSTANCE
# =====================================================

export_service = ExportService()