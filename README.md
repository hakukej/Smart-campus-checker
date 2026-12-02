Smart Campus Room Availability Checker

Project Overview

The Smart Campus Room Availability Checker is a Python application that helps users find suitable campus rooms based on capacity, equipment, and booking availability.

The project includes:
- A catalog of four fictional campus rooms.
- Room filtering by required capacity and equipment.
- Booking validation based on time intervals.
- Room-specific availability checking.
- Clear search results and an empty-state message.
- Automated tests using Python's built-in `unittest` framework.

2. Project Structure

```text
code/
│
├── booking.py          # Compatibility facade
├── models.py           # Room data model
├── catalog.py          # Room catalog
├── rules.py             # Booking validation rules
├── services.py          # Room filtering and availability
├── presentation.py     # Search result formatting
├── test_booking.py     # Automated tests\n├── AGENTS.md           # Agent instructions\n└── ASSIGNMENT_05_AUDIT.md # Assignment audit
```

3. Requirements

- Python 3.8 or newer.
- No external Python packages are required.

The project uses Python standard library modules, including:
- `dataclasses`
- `typing`
- `unittest`
- `copy`

4. Setup

**Step 1. Download or clone the project.**

**Step 2. Open a terminal and navigate to the project directory:**

```bash
cd project-root
```

**Step 3. Check your Python version:**

```bash
python --version
```

If your system uses `python3`, run:

```bash
python3 --version
```

No additional dependencies need to be installed.

5. Run the Project

The project currently provides its functionality through Python modules rather than a graphical user interface.

You can test the room catalog and filtering functionality by running:

```bash
python -c "from catalog import get_room_catalog; from services import filter_rooms; from presentation import format_room_search_results; rooms = filter_rooms(get_room_catalog(), capacity=40, required_equipment=['Computers']); print(format_room_search_results(rooms))"
```

Expected output:

```text
Available Rooms:
- Computer Lab Beta (Capacity: 40, Equipment: Computers, Projector, Whiteboard)
```

To check room availability, you can run:

```bash
python -c "from services import check_room_availability; print(check_room_availability('room_404', 480, 540, 470))"
```

Expected output:

```text
True
```

6. Run Tests

The project uses Python's built-in `unittest` framework.

To execute all tests, run:

```bash
python -m unittest -v test_booking
```

Alternatively, run:

```bash
python -m unittest discover -s . -p 'test_*.py' -v
```

The test suite covers:
- Original booking validation requirements (AC1–AC5).
- Room capacity filtering (F1).
- Equipment filtering (F2).
- Blocked room restrictions (F3).
- Empty-state handling (F4).
- Room-specific availability and room switching (F5).
- Booking data integrity.
- Presentation output.

**Expected final result:**

```text
Ran 19 tests

OK
```

All 19 tests passed during the final verification.

7. Booking Rules

The application follows these booking rules:

1. The requested start time must be in the future.
2. The end time must be later than the start time.
3. A booking cannot exceed 120 minutes.
4. Blocked rooms cannot be booked.
5. Existing bookings cannot overlap with a new booking.
6. Bookings with touching endpoints are allowed.
7. Existing booking data must remain unchanged during availability checks.

8. Limitations

- Room information is stored in the source code.
- No database or persistent storage is used.
- No user authentication is implemented.
- No live campus booking system is connected.
- The project currently uses text-based presentation rather than a graphical user interface.

9. Technologies Used

- Python
- Dataclasses
- Type hints
- Unittest

10. Project Purpose

This project demonstrates modular software design, separation of responsibilities, reusable booking validation logic, room filtering, and automated testing.