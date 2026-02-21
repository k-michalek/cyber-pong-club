# 🏓 Cyber Pong API (Backend)

This is the official backend for the Ping Pong Club settlement system. It manages the SQLite database, calculates debts (including Multisport cards), and serves data to the React frontend.

## 🛠️ Tech Stack
* **Framework:** FastAPI
* **Database:** SQLite3
* **Package Manager:** [uv](https://docs.astral.sh/uv/)
* **Code Quality:** Ruff (Linter/Formatter), Mypy (Static Type Checker), Pytest (Testing framework)

---

## 🚀 Local Setup & Development

We use `uv` for dependency management. There is no need to manually create virtual environments (`venv`) - `uv` handles it automatically.

### 1. Install dependencies
```bash
# This automatically creates a .venv and installs packages from pyproject.toml
uv sync
```

### 2. Run the development server
```bash
# Runs Uvicorn on port 8000 with auto-reload enabled
uv run uvicorn main:app --reload
```
*Once running, the interactive API documentation (Swagger UI) is available at: `http://127.0.0.1:8000/docs`.*

---

## 🧪 Code Quality & Testing (QA)

We enforce static typing and strict PEP-8 code formatting. Before committing your code, ensure it passes the following checks:

**Format the code (`Ruff` instead of `Black`/`isort`):**
```bash
uv run ruff format .
```

**Check for linting errors (`Ruff` instead of `Flake8`):**
```bash
uv run ruff check . --fix
```

**Run Static Type Checking (`Mypy`):**
```bash
uv run mypy .
```

**Run Tests (`Pytest`):**
```bash
uv run pytest
```
*Note: The test suite automatically creates and uses a temporary database (`test_dashboard.db`), which is safely cleaned up after execution.*
