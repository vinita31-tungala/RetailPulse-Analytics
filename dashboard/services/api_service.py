# =====================================================
# IMPORTS
# =====================================================

import requests
import pandas as pd

from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from dashboard.config import Config


# =====================================================
# SESSION CONFIGURATION
# =====================================================

session = requests.Session()

retry_strategy = Retry(

    total=3,

    backoff_factor=1,

    status_forcelist=[

        429,
        500,
        502,
        503,
        504
    ],

    allowed_methods=[

        "GET",
        "POST",
        "PUT",
        "DELETE"
    ]
)

adapter = HTTPAdapter(

    max_retries=retry_strategy
)

session.mount(

    "http://",
    adapter
)

session.mount(

    "https://",
    adapter
)


# =====================================================
# API SERVICE
# =====================================================

class APIService:

    def __init__(self):

        self.base_url = Config.API_BASE_URL

        self.timeout = Config.API_TIMEOUT

    # =================================================
    # BUILD URL
    # =================================================

    def build_url(self, endpoint):

        endpoint = endpoint.lstrip("/")

        return f"{self.base_url}/{endpoint}"

    # =================================================
    # GET REQUEST
    # =================================================

    def get(self, endpoint, params=None):

        try:

            response = session.get(

                self.build_url(endpoint),

                params=params,

                timeout=self.timeout
            )

            response.raise_for_status()

            return response.json()

        except requests.exceptions.Timeout:

            return {

                "success": False,
                "message": "Request timeout."
            }

        except requests.exceptions.ConnectionError:

            return {

                "success": False,
                "message": "Connection failed."
            }

        except requests.exceptions.HTTPError as error:

            return {

                "success": False,
                "message": str(error)
            }

        except Exception as error:

            return {

                "success": False,
                "message": str(error)
            }

    # =================================================
    # POST REQUEST
    # =================================================

    def post(self, endpoint, payload=None):

        try:

            response = session.post(

                self.build_url(endpoint),

                json=payload,

                timeout=self.timeout
            )

            response.raise_for_status()

            return response.json()

        except Exception as error:

            return {

                "success": False,
                "message": str(error)
            }

    # =================================================
    # DATAFRAME FETCH
    # =================================================

    def get_dataframe(self, endpoint):

        data = self.get(endpoint)

        if not data:

            return pd.DataFrame()

        if isinstance(data, dict):

            data = data.get("data", [])

        if not isinstance(data, list):

            return pd.DataFrame()

        return pd.DataFrame(data)


# =====================================================
# SERVICE INSTANCE
# =====================================================

api_service = APIService()