# =========================================================
# IMPORTS
# =========================================================

from datetime import datetime


# =========================================================
# CURRENCY FORMATTER
# =========================================================

def format_currency(value):

    try:

        return f"${float(value):,.2f}"

    except Exception:

        return "$0.00"


# =========================================================
# NUMBER FORMATTER
# =========================================================

def format_number(value):

    try:

        return f"{int(value):,}"

    except Exception:

        return "0"


# =========================================================
# PERCENTAGE FORMATTER
# =========================================================

def format_percentage(value):

    try:

        return f"{float(value):.2f}%"

    except Exception:

        return "0.00%"


# =========================================================
# DATE FORMATTER
# =========================================================

def format_date(date_value):

    try:

        if isinstance(date_value, str):

            date_value = datetime.fromisoformat(
                date_value.replace("Z", "")
            )

        return date_value.strftime("%d %b %Y")

    except Exception:

        return "N/A"


# =========================================================
# DATETIME FORMATTER
# =========================================================

def format_datetime(date_value):

    try:

        if isinstance(date_value, str):

            date_value = datetime.fromisoformat(
                date_value.replace("Z", "")
            )

        return date_value.strftime(
            "%d %b %Y • %I:%M %p"
        )

    except Exception:

        return "N/A"


# =========================================================
# TITLE FORMATTER
# =========================================================

def format_title(text):

    if not text:

        return ""

    return str(text).replace("_", " ").title()


# =========================================================
# PAYMENT TYPE FORMATTER
# =========================================================

def format_payment_type(payment_type):

    mapping = {

        "credit_card": "Credit Card",

        "debit_card": "Debit Card",

        "boleto": "Boleto",

        "voucher": "Voucher",

        "upi": "UPI",

        "net_banking": "Net Banking"
    }

    return mapping.get(
        payment_type,
        format_title(payment_type)
    )


# =========================================================
# STATUS BADGE FORMATTER
# =========================================================

def format_status(status):

    if not status:

        return "Unknown"

    return str(status).capitalize()


# =========================================================
# TRUNCATE TEXT
# =========================================================

def truncate_text(text, limit=50):

    if not text:

        return ""

    text = str(text)

    if len(text) <= limit:

        return text

    return text[:limit] + "..."