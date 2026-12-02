from typing import List
from models import Room

def format_room_search_results(rooms: List[Room]) -> str:
    if not rooms:
        return "No rooms match your requirements."
    
    lines = ["Available Rooms:"]
    for r in rooms:
        eq = ", ".join(r.equipment)
        lines.append(f"- {r.name} (Capacity: {r.capacity}, Equipment: {eq})")
    return "\n".join(lines)