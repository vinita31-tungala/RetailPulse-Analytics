# =========================================================
# APPLICATION CONSTANTS
# =========================================================

APP_NAME = "Retail Analytics Platform"

APP_VERSION = "2.0.0"

DEFAULT_TIMEOUT = 15

DEFAULT_PAGE_SIZE = 10

MAX_PAGE_SIZE = 100


# =========================================================
# API ENDPOINTS
# =========================================================

API_ENDPOINTS = {

    "KPIS": "/kpis",

    "MONTHLY_REVENUE": "/monthly-revenue",

    "PAYMENT_ANALYSIS": "/payment-analysis",

    "REVENUE_BY_STATE": "/revenue-by-state",

    "TOP_PRODUCTS": "/top-products",

    "CUSTOMERS": "/customers",

    "ORDERS": "/orders",

    "PRODUCTS": "/products",

    "LOGIN": "/auth/login",

    "REGISTER": "/auth/register",

    "PROFILE": "/auth/profile"
}


# =========================================================
# STATUS COLORS
# =========================================================

STATUS_COLORS = {

    "success": "#10B981",

    "danger": "#EF4444",

    "warning": "#F59E0B",

    "primary": "#2563EB",

    "secondary": "#6B7280",

    "purple": "#7C3AED"
}


# =========================================================
# ORDER STATUS
# =========================================================

ORDER_STATUS = [

    "processing",

    "shipped",

    "delivered",

    "cancelled",

    "returned"
]


# =========================================================
# PAYMENT TYPES
# =========================================================

PAYMENT_TYPES = [

    "credit_card",

    "debit_card",

    "voucher",

    "boleto",

    "upi",

    "net_banking"
]


# =========================================================
# YEARS
# =========================================================

AVAILABLE_YEARS = [

    2016,
    2017,
    2018
]


# =========================================================
# EXPORT FORMATS
# =========================================================

EXPORT_FORMATS = [

    "csv",

    "excel",

    "pdf"
]


# =========================================================
# TABLE CONFIG
# =========================================================

TABLE_STYLE = {

    "borderRadius": "18px",

    "overflow": "hidden",

    "backgroundColor": "#FFFFFF"
}