# AGENTS.md

## Project purpose
Smart Campus Room Availability Checker: a small Python application for filtering fictional campus rooms and validating booking time intervals.

## Architecture
- `models.py`: `Room` data model.
- `catalog.py`: fictional room catalog.
- `rules.py`: pure booking validation rules.
- `services.py`: room filtering and availability operations.
- `presentation.py`: text formatting.
- `booking.py`: backward-compatible re-export facade.
- `test_booking.py`: automated tests.

## Setup
- Requires Python 3.8 or newer.
- Uses only the Python standard library; do not install dependencies.
- Run commands from the repository root.

## Safe verification commands
- `python --version`
- `python -m py_compile booking.py catalog.py models.py presentation.py rules.py services.py`
- `python -m unittest -v test_booking`
- `python -m unittest discover -s . -p 'test_*.py' -v`

## Conventions
- Keep booking validation deterministic and side-effect free.
- Keep models, catalog data, business rules, services, and presentation separate.
- Add or update tests for every behavior change.
- Preserve AC1–AC5 and F1–F5 unless requirements are explicitly changed.
- Use type hints and standard-library functionality.

## Agent safeguards
- Do not add secrets, credentials, personal data, or real campus booking data.
- Do not connect to external services or introduce network calls.
- Do not deploy, publish, or modify production systems.
- Do not run destructive commands or delete user data.
- Do not change dependencies without explicit human approval.
- Keep changes small and explain the reason for each changed file.
- Run the documented tests and syntax check after changes; report actual output.
- Do not claim tests passed if they were not run.
- Require human review of diffs and explicit approval before merge or release.
