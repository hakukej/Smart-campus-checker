from typing import List, Tuple

def can_book(start: int, end: int, now: int, blocked: bool, existing: List[Tuple[int, int]]) -> bool:
    # AC1: Validate range of 'now'
    if not (0 <= now <= 1439):
        return False

    # AC1: Validate range of start and end, and ensure start is strictly after now
    if not (0 <= start < end <= 1440):
        return False
    if start <= now:
        return False

    # AC2: Duration must not exceed 120 minutes (exactly 120 is allowed)
    if (end - start) > 120:
        return False

    # AC3: Reject request if the room is blocked
    if blocked:
        return False

    # AC4: Reject overlap with existing bookings (touching endpoints are allowed)
    for ext_start, ext_end in existing:
        if start < ext_end and ext_start < end:
            return False

    # AC5: Return True and do not modify inputs or existing bookings
    return True