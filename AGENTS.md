# AGENTS.md

## Cursor Cloud specific instructions

### Overview

This is a **Gold Jewelry Business Management System** — a single-process Python/Tkinter desktop GUI app with an embedded SQLite database. There are no external services, APIs, or containers.

### Tech Stack

- **Python 3.12** with **Tkinter** (GUI) and **sqlite3** (database)
- All core functionality uses Python standard library only
- Database (`gold_jewelry.db`) is auto-created on first run in the working directory

### Running the Application

- **With display**: `DISPLAY=:1 python3 main.py`
- **Headless (for CI/testing)**: `xvfb-run -a python3 main.py`
- The app requires `python3-tk` system package (not installable via pip)

### Lint & Formatting

- `black --check *.py` — code formatting check (note: existing code does not pass black formatting)
- `pyright *.py` — type checking (note: existing code has pre-existing type errors)

### Tests

- No automated tests exist in the codebase. `pytest` is available if tests are added.

### Important Notes

- The SQLite database file `gold_jewelry.db` is created automatically on first launch with default/seed data. Delete it to reset.
- The app window is 1400x900. Ensure display resolution accommodates this when testing via `computerUse`.
- Dev tools (`pytest`, `black`, `pyright`) are installed to `~/.local/bin` — ensure `PATH` includes this directory.
