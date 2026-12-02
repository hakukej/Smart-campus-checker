"""Backward-compatible public imports for the room booking application.

Implementation lives in focused modules; this module only re-exports the
previously exposed API.
"""

from models import Room
from catalog import get_room_catalog
from rules import can_book
from services import filter_rooms, check_room_availability

__all__ = [
    "Room",
    "get_room_catalog",
    "can_book",
    "filter_rooms",
    "check_room_availability",
]
