# =========================================================
# dashboard/utils/api.py
# HIGH PERFORMANCE API + CACHE LAYER
# FINAL STABLE VERSION
# =========================================================

# =========================================================
# IMPORTS
# =========================================================

import logging
import requests
import pandas as pd

from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from dashboard.config import (
    API_BASE_URL,
    API_TIMEOUT
)

# =========================================================
# IMPORT CACHE HELPERS
# =========================================================

from dashboard.utils.cache import (
    get_cache,
    set_cache,
    clear_cache
)

# =========================================================
# LOGGING CONFIG
# =========================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)

# =========================================================
# SESSION CONFIG
# =========================================================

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

    allowed_methods=["GET"]
)

adapter = HTTPAdapter(
    max_retries=retry_strategy
)

session.mount("http://", adapter)
session.mount("https://", adapter)

# =========================================================
# CACHE KEY
# =========================================================

def _cache_key(endpoint, data_type="json"):

    return f"{data_type}:{endpoint}"

# =========================================================
# SAFE REQUEST CORE
# =========================================================

def _safe_get(endpoint):

    url = f"{API_BASE_URL}/{endpoint}"

    try:

        response = session.get(
            url,
            timeout=API_TIMEOUT
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:

        logger.error(
            f"TIMEOUT ERROR | {endpoint}"
        )

        return None

    except requests.exceptions.ConnectionError:

        logger.error(
            f"CONNECTION ERROR | {endpoint}"
        )

        return None

    except requests.exceptions.HTTPError as e:

        logger.error(
            f"HTTP ERROR | {endpoint} | {e}"
        )

        return None

    except ValueError:

        logger.error(
            f"INVALID JSON RESPONSE | {endpoint}"
        )

        return None

    except Exception as e:

        logger.error(
            f"UNKNOWN API ERROR | {endpoint} | {e}"
        )

        return None

# =========================================================
# NORMALIZE RESPONSE
# =========================================================

def _normalize_dataframe_data(data):

    if data is None:

        return []

    # =====================================================
    # DICT RESPONSE
    # =====================================================

    if isinstance(data, dict):

        if (
            "data" in data and
            isinstance(data["data"], list)
        ):

            return data["data"]

        return [data]

    # =====================================================
    # LIST RESPONSE
    # =====================================================

    if isinstance(data, list):

        return data

    return []

# =========================================================
# FETCH DATAFRAME
# =========================================================

def fetch_dataframe(
    endpoint,
    force_refresh=False
):

    cache_key = _cache_key(
        endpoint,
        "dataframe"
    )

    # =====================================================
    # CACHE HIT
    # =====================================================

    if not force_refresh:

        cached_df = get_cache(cache_key)

        if cached_df is not None:

            logger.info(
                f"CACHE HIT | DATAFRAME | {endpoint}"
            )

            return cached_df.copy()

    # =====================================================
    # API FETCH
    # =====================================================

    logger.info(
        f"API FETCH | DATAFRAME | {endpoint}"
    )

    raw_data = _safe_get(endpoint)

    cleaned_data = _normalize_dataframe_data(
        raw_data
    )

    try:

        df = pd.DataFrame(cleaned_data)

        if df.empty:

            logger.warning(
                f"EMPTY DATAFRAME | {endpoint}"
            )

        # =================================================
        # STORE CACHE
        # =================================================

        set_cache(
            cache_key,
            df
        )

        return df.copy()

    except Exception as e:

        logger.error(
            f"DATAFRAME BUILD ERROR | {endpoint} | {e}"
        )

        return pd.DataFrame()

# =========================================================
# FETCH JSON
# =========================================================

def fetch_json(
    endpoint,
    force_refresh=False
):

    cache_key = _cache_key(
        endpoint,
        "json"
    )

    # =====================================================
    # CACHE HIT
    # =====================================================

    if not force_refresh:

        cached_data = get_cache(cache_key)

        if cached_data is not None:

            logger.info(
                f"CACHE HIT | JSON | {endpoint}"
            )

            return cached_data

    # =====================================================
    # API FETCH
    # =====================================================

    logger.info(
        f"API FETCH | JSON | {endpoint}"
    )

    data = _safe_get(endpoint)

    # =====================================================
    # SAFE NORMALIZATION
    # =====================================================

    if isinstance(data, dict):

        normalized_data = data

    elif isinstance(data, list):

        normalized_data = {
            "data": data
        }

    else:

        normalized_data = {}

    # =====================================================
    # STORE CACHE
    # =====================================================

    set_cache(
        cache_key,
        normalized_data
    )

    return normalized_data

# =========================================================
# SAFE KPI GETTER
# =========================================================

def safe_kpi_value(
    data,
    key,
    default=0
):

    try:

        if not isinstance(data, dict):

            return default

        value = data.get(
            key,
            default
        )

        return default if value is None else value

    except Exception:

        return default

# =========================================================
# SAFE COLUMN CHECK
# =========================================================

def has_columns(df, columns):

    if df is None:

        return False

    if not isinstance(df, pd.DataFrame):

        return False

    if df.empty:

        return False

    return all(
        column in df.columns
        for column in columns
    )

# =========================================================
# CACHE MANAGEMENT
# =========================================================

def clear_endpoint_cache(endpoint):

    clear_cache(
        _cache_key(endpoint, "json")
    )

    clear_cache(
        _cache_key(endpoint, "dataframe")
    )

    logger.info(
        f"CACHE CLEARED | {endpoint}"
    )

# =========================================================
# PRELOAD ENDPOINTS
# =========================================================

def preload_endpoints():

    endpoints = [

        "kpis",

        "monthly-revenue",

        "top-products",

        "top-customers",

        "payment-analysis",

        "revenue-by-state"
    ]

    logger.info(
        "STARTING CACHE PRELOAD..."
    )

    for endpoint in endpoints:

        try:

            fetch_json(endpoint)

            fetch_dataframe(endpoint)

            logger.info(
                f"PRELOADED | {endpoint}"
            )

        except Exception as e:

            logger.error(
                f"PRELOAD FAILED | {endpoint} | {e}"
            )

    logger.info(
        "CACHE PRELOAD COMPLETED"
    )