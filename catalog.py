from typing import Dict
from models import Room

def get_room_catalog() -> Dict[str, Room]:
    return {
        "room_101": Room(
            id="room_101",
            name="Seminar Room Alpha",
            capacity=25,
            equipment=["Projector", "Whiteboard"],
            blocked=False,
            bookings=[(480, 540)]
        ),
        "room_202": Room(
            id="room_202",
            name="Computer Lab Beta",
            capacity=40,
            equipment=["Computers", "Projector", "Whiteboard"],
            blocked=False,
            bookings=[]
        ),
        "room_303": Room(
            id="room_303",
            name="Executive Boardroom Gamma",
            capacity=15,
            equipment=["Smart TV", "Video Conference", "Whiteboard"],
            blocked=True,
            bookings=[]
        ),
        "room_404": Room(
            id="room_404",
            name="Lecture Theater Delta",
            capacity=100,
            equipment=["Projector", "Microphone", "Speakers"],
            blocked=False,
            bookings=[(600, 720)]
        )
    }