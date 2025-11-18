"""
Utility helper functions used across service modules.
"""

import urllib.parse


def normalize_title(title: str) -> str:
    """Normalize and clean a movie title before making API calls."""
    return title.strip().lower()


def encode_query(text: str) -> str:
    """URL-encode a string for safe usage in HTTP requests."""
    return urllib.parse.quote_plus(text)


def truncate_text(text: str, limit: int = 300) -> str:
    """
    Shorten text to a max length.

    Useful for long movie plots that may exceed Telegram caption limits.
    """
    if len(text) <= limit:
        return text
    return text[: limit - 3] + "..."


def safe_get(data: dict, key: str, default: str = "N/A") -> str:
    """
    Safely extract a key from a dict with a fallback value.

    Avoids KeyError and ensures we always return readable text.
    """
    return data.get(key, default) or default