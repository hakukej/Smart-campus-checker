from dataclasses import dataclass, field
from typing import List, Tuple

@dataclass
class Room:
    id: str
    name: str
    capacity: int
    equipment: List[str]
    blocked: bool
    bookings: List[Tuple[int, int]] = field(default_factory=list)