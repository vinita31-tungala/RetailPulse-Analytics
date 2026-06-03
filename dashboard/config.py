# =====================================================
# IMPORTS
# =====================================================

import os
from pathlib import Path

# =====================================================
# BASE DIRECTORY
# =====================================================

BASE_DIR = Path(__file__).resolve().parent

# =====================================================
# APPLICATION INFO
# =====================================================

APP_NAME = "Retail Analytics Platform"
APP_TITLE = APP_NAME

APP_VERSION = "1.0.0"
APP_DESCRIPTION = "Enterprise Retail Analytics Dashboard"

# =====================================================
# ENVIRONMENT
# =====================================================

ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
DEBUG = ENVIRONMENT == "development"

# =====================================================
# SECURITY
# =====================================================

SECRET_KEY = os.getenv("SECRET_KEY", "retail-analytics-secret-key")
SESSION_TIMEOUT_MINUTES = 30

# =====================================================
# API CONFIGURATION
# =====================================================

API_HOST = os.getenv("API_HOST", "127.0.0.1")
API_PORT = os.getenv("API_PORT", "5000")

API_BASE_URL = f"http://{API_HOST}:{API_PORT}/api"
API_TIMEOUT = 10

# =====================================================
# PATH CONFIGURATION
# =====================================================

ASSETS_DIR = BASE_DIR / "assets"
EXPORTS_DIR = BASE_DIR / "exports"
DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"

EXPORTS_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)

# =====================================================
# TABLE CONFIGURATION
# =====================================================

DEFAULT_PAGE_SIZE = 10
MAX_PAGE_SIZE = 100
TABLE_EXPORT_FORMAT = "xlsx"

# =====================================================
# CHART CONFIGURATION
# =====================================================

CHART_HEIGHT = 420
CHART_TEMPLATE = "plotly_white"
CHART_BACKGROUND = "#FFFFFF"
PLOT_BACKGROUND = "#F9FAFB"

DEFAULT_FONT_COLOR = "#111827"
DEFAULT_FONT_SIZE = 13

# =====================================================
# THEME CONFIGURATION
# =====================================================

SIDEBAR_WIDTH = "280px"

LIGHT_THEME = {
    "background": "#F3F4F6",
    "sidebar_bg": "#111827"
}

DARK_THEME = {
    "background": "#0B1220",
    "sidebar_bg": "#0F172A"
}

DEFAULT_THEME = "light"

# =====================================================
# COLORS
# =====================================================

PRIMARY_COLOR = "#2563EB"
SECONDARY_COLOR = "#7C3AED"
SUCCESS_COLOR = "#10B981"
WARNING_COLOR = "#F59E0B"
DANGER_COLOR = "#EF4444"
INFO_COLOR = "#06B6D4"

# =====================================================
# KPI CONFIGURATION
# =====================================================

KPI_CARD_HEIGHT = 170
KPI_ICON_SIZE = 64
KPI_BORDER_RADIUS = 22

# =====================================================
# REPORT CONFIGURATION
# =====================================================

REPORT_FILE_PREFIX = "retail_analytics_report"
ENABLE_REPORT_EXPORT = True

# =====================================================
# CACHE CONFIGURATION
# =====================================================

ENABLE_CACHE = False
CACHE_TIMEOUT = 300

# =====================================================
# DATE CONFIGURATION
# =====================================================

DEFAULT_START_YEAR = 2016
DEFAULT_END_YEAR = 2018
AVAILABLE_YEARS = [2016, 2017, 2018]

# =====================================================
# DASH SETTINGS
# =====================================================

ENABLE_AI_INSIGHTS = True
ENABLE_DARK_MODE = True
ENABLE_NOTIFICATIONS = True
ENABLE_AUTO_REFRESH = False
AUTO_REFRESH_INTERVAL = 300000

# =====================================================
# EXPORT FORMATS
# =====================================================

SUPPORTED_EXPORT_FORMATS = ["csv", "xlsx", "pdf"]

# =====================================================
# FILTER DEFAULTS
# =====================================================

DEFAULT_PAYMENT_TYPE = "all"
DEFAULT_REVENUE_RANGE = [0, 1000000]

# =====================================================
# FLAGS
# =====================================================

ENABLE_DEBUG_BANNERS = DEBUG
ENABLE_CALLBACK_VALIDATION = True

# =====================================================
# COMMON CHART LAYOUT
# =====================================================

COMMON_LAYOUT = dict(
    template=CHART_TEMPLATE,
    paper_bgcolor=CHART_BACKGROUND,
    plot_bgcolor=PLOT_BACKGROUND,
    font=dict(color=DEFAULT_FONT_COLOR, size=DEFAULT_FONT_SIZE),
    title=dict(x=0.03, font=dict(size=20, color=DEFAULT_FONT_COLOR)),
    margin=dict(l=25, r=25, t=70, b=45),
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=-0.22,
        xanchor="center",
        x=0.5
    ),
    autosize=True
)