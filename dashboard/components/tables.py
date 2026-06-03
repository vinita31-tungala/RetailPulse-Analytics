# dashboard/components/tables.py

# =====================================================
# IMPORTS
# =====================================================

from dash import dash_table
from dashboard.config import (
    DEFAULT_PAGE_SIZE,
    PRIMARY_COLOR
)


# =====================================================
# COMMON TABLE STYLING
# =====================================================

COMMON_TABLE_STYLE = {

    "border": "none",

    "borderRadius": "18px",

    "overflow": "hidden",

    "backgroundColor": "#FFFFFF"
}


# =====================================================
# CREATE DATA TABLE
# =====================================================

def create_data_table(
    table_id,
    dataframe,
    page_size=DEFAULT_PAGE_SIZE,
    export_format="xlsx"
):

    return dash_table.DataTable(

        id=table_id,

        columns=[

            {
                "name": column.replace("_", " ").title(),
                "id": column
            }

            for column in dataframe.columns
        ],

        data=dataframe.to_dict("records"),

        page_size=page_size,

        sort_action="native",

        filter_action="native",

        page_action="native",

        export_format=export_format,

        export_headers="display",

        style_table={

            "overflowX": "auto",

            **COMMON_TABLE_STYLE
        },

        style_header={

            "backgroundColor": "#111827",

            "color": "white",

            "fontWeight": "700",

            "fontSize": "14px",

            "border": "none",

            "padding": "14px"
        },

        style_cell={

            "padding": "14px",

            "fontSize": "14px",

            "fontFamily": "Segoe UI",

            "color": "#374151",

            "borderBottom": "1px solid #E5E7EB",

            "textAlign": "left",

            "minWidth": "120px",

            "width": "120px",

            "maxWidth": "280px",

            "whiteSpace": "normal"
        },

        style_data={

            "backgroundColor": "#FFFFFF"
        },

        style_data_conditional=[

            {
                "if": {"row_index": "odd"},
                "backgroundColor": "#F9FAFB"
            },

            {
                "if": {"state": "active"},
                "border": f"1px solid {PRIMARY_COLOR}"
            }
        ],

        style_filter={

            "backgroundColor": "#F3F4F6",

            "border": "1px solid #CBD5E1",

            "color": "#111827"
        },

        css=[

            {
                "selector": ".dash-spreadsheet-menu",
                "rule": "padding: 10px;"
            }
        ]
    )