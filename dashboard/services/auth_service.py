# =====================================================
# IMPORTS
# =====================================================

import hashlib
import secrets
from datetime import datetime, timedelta


# =====================================================
# AUTH SERVICE
# =====================================================

class AuthService:

    def __init__(self):

        self.active_sessions = {}

    # =================================================
    # HASH PASSWORD
    # =================================================

    def hash_password(self, password):

        return hashlib.sha256(

            password.encode()

        ).hexdigest()

    # =================================================
    # VERIFY PASSWORD
    # =================================================

    def verify_password(

        self,
        password,
        hashed_password
    ):

        return (

            self.hash_password(password)
            == hashed_password
        )

    # =================================================
    # CREATE SESSION
    # =================================================

    def create_session(

        self,
        user_email
    ):

        token = secrets.token_hex(32)

        self.active_sessions[token] = {

            "email": user_email,

            "created_at": datetime.utcnow(),

            "expires_at": datetime.utcnow() + timedelta(hours=12)
        }

        return token

    # =================================================
    # VALIDATE SESSION
    # =================================================

    def validate_session(self, token):

        session = self.active_sessions.get(token)

        if not session:

            return False

        if datetime.utcnow() > session["expires_at"]:

            del self.active_sessions[token]

            return False

        return True

    # =================================================
    # DESTROY SESSION
    # =================================================

    def destroy_session(self, token):

        if token in self.active_sessions:

            del self.active_sessions[token]

            return True

        return False


# =====================================================
# INSTANCE
# =====================================================

auth_service = AuthService()