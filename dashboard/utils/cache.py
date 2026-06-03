# =====================================================
# dashboard/utils/cache.py
# PROFESSIONAL IN-MEMORY CACHE SYSTEM
# =====================================================

from threading import Lock
from datetime import datetime


# =====================================================
# GLOBAL CACHE
# =====================================================

_CACHE = {}

_CACHE_METADATA = {
    "last_updated": None
}

_CACHE_LOCK = Lock()


# =====================================================
# SET CACHE
# =====================================================

def set_cache(key, value):

    with _CACHE_LOCK:

        _CACHE[key] = value

        _CACHE_METADATA["last_updated"] = (
            datetime.utcnow()
        )


# =====================================================
# GET CACHE
# =====================================================

def get_cache(key, default=None):

    with _CACHE_LOCK:

        return _CACHE.get(key, default)


# =====================================================
# GET ALL CACHE
# =====================================================

def get_all_cache():

    with _CACHE_LOCK:

        return _CACHE.copy()


# =====================================================
# CLEAR CACHE
# =====================================================

def clear_cache():

    with _CACHE_LOCK:

        _CACHE.clear()

        _CACHE_METADATA["last_updated"] = (
            datetime.utcnow()
        )


# =====================================================
# CACHE EXISTS
# =====================================================

def cache_exists(key):

    with _CACHE_LOCK:

        return key in _CACHE


# =====================================================
# CACHE INFO
# =====================================================

def cache_info():

    with _CACHE_LOCK:

        return {

            "keys": list(_CACHE.keys()),

            "total_items": len(_CACHE),

            "last_updated": (
                _CACHE_METADATA["last_updated"]
            )
        }