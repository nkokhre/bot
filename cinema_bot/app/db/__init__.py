"""Expose common DB operations for easier import."""

from .database import (
    init_db,
    save_history,
    increment_stats,
    get_history,
    get_stats,
)

__all__ = [
    "init_db",
    "save_history",
    "increment_stats",
    "get_history",
    "get_stats",
]