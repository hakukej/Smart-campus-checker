from typing import List, Dict, Optional
from models import Room
from catalog import get_room_catalog
from rules import can_book

def filter_rooms(catalog: Dict[str, Room], capacity: Optional[int] = None, required_equipment: Optional[List[str]] = None) -> List[Room]:
    matched = []
    for room in catalog.values():
        if room.blocked:
            continue
        if capacity is not None and room.capacity < capacity:
            continue
        if required_equipment:
            if not all(item in room.equipment for item in required_equipment):
                continue
        matched.append(room)
    return matched

def check_room_availability(room_id: str, start: int, end: int, now: int, catalog: Optional[Dict[str, Room]] = None) -> bool:
    if catalog is None:
        catalog = get_room_catalog()
    if room_id not in catalog:
        return False
    room = catalog[room_id]
    return can_book(start, end, now, room.blocked, room.bookings)