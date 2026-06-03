# =========================================================
# IMPORTS
# =========================================================

import re


# =========================================================
# EMAIL VALIDATOR
# =========================================================

def validate_email(email):

    if not email:

        return False, "Email is required."

    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    if not re.match(pattern, email):

        return False, "Invalid email address."

    return True, ""


# =========================================================
# PASSWORD VALIDATOR
# =========================================================

def validate_password(password):

    if not password:

        return False, "Password is required."

    if len(password) < 8:

        return False, "Password must contain at least 8 characters."

    if not re.search(r"[A-Z]", password):

        return False, "Password must contain an uppercase letter."

    if not re.search(r"[a-z]", password):

        return False, "Password must contain a lowercase letter."

    if not re.search(r"\d", password):

        return False, "Password must contain a number."

    return True, ""


# =========================================================
# NAME VALIDATOR
# =========================================================

def validate_name(name):

    if not name:

        return False, "Name is required."

    if len(name.strip()) < 3:

        return False, "Name is too short."

    return True, ""


# =========================================================
# PHONE VALIDATOR
# =========================================================

def validate_phone(phone):

    if not phone:

        return False, "Phone number is required."

    pattern = r"^[0-9]{10}$"

    if not re.match(pattern, phone):

        return False, "Invalid phone number."

    return True, ""


# =========================================================
# REQUIRED FIELD VALIDATOR
# =========================================================

def validate_required(value, field_name):

    if value is None:

        return False, f"{field_name} is required."

    if isinstance(value, str):

        if not value.strip():

            return False, f"{field_name} is required."

    return True, ""