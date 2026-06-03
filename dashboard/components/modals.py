# dashboard/components/modals.py

# =====================================================
# IMPORTS
# =====================================================

import dash_bootstrap_components as dbc
from dash import html


# =====================================================
# CONFIRMATION MODAL
# =====================================================

def create_confirmation_modal(
    modal_id,
    title,
    message
):

    return dbc.Modal(

        [

            dbc.ModalHeader(

                dbc.ModalTitle(title)
            ),

            dbc.ModalBody(

                html.P(
                    message,
                    className="mb-0"
                )
            ),

            dbc.ModalFooter(

                [

                    dbc.Button(

                        "Cancel",

                        id=f"{modal_id}-cancel",

                        color="secondary",

                        className="me-2"
                    ),

                    dbc.Button(

                        "Confirm",

                        id=f"{modal_id}-confirm",

                        color="primary"
                    )
                ]
            )
        ],

        id=modal_id,

        centered=True,

        backdrop="static",

        keyboard=False
    )