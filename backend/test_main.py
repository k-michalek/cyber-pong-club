import gc
import os
from typing import Generator

import pytest
from fastapi.testclient import TestClient

import main

# Override the DB file name to a TEST DB BEFORE we use the app
main.DB_FILE = "test_dashboard.db"

from main import app, init_db  # noqa: E402

# Create a test client (simulates React frontend)
client = TestClient(app)


@pytest.fixture(autouse=True)
def setup_and_teardown_db() -> Generator[None, None, None]:
    """Fixture to clean up the test database before and after each test."""
    # Attempt to remove the old test database
    try:
        if os.path.exists(main.DB_FILE):
            os.remove(main.DB_FILE)
    except PermissionError:
        pass

    init_db()

    yield

    # Clean up after test
    # Force Python to immediately collect garbage
    gc.collect()

    try:
        if os.path.exists(main.DB_FILE):
            os.remove(main.DB_FILE)
    except PermissionError:
        pass


def test_empty_dashboard_works() -> None:
    """Checks if a fresh database correctly returns an empty dashboard."""
    response = client.get("/api/dashboard")
    assert response.status_code == 200
    data = response.json()

    assert data["summary"]["total_weeks"] == 0
    assert len(data["players"]) == 6  # 6 default players


def test_multisport_and_treasurer_logic() -> None:
    """
    Business logic test:
    Cost: 60 PLN.
    Present: Kamil (Treasurer), Rafał (Multisport), Arek (Regular player).
    Paying players (no Multisport): Kamil and Arek (2 people).
    Cost per person: 30 PLN.
    Therefore:
    - Arek gets 30 PLN debt.
    - Rafał has Multisport, so his debt is 0 PLN.
    - Kamil pays the bill, including his part, so as Treasurer his debt is 0 PLN.
    """
    payload = {
        "date_played": "2026-02-20",
        "total_cost": 60.0,
        "present_players": ["Kamil", "Rafał", "Arek"],
        "multisport_players": ["Rafał"],
    }

    response = client.post("/api/sessions", json=payload)
    assert response.status_code == 200

    # Fetch the updated dashboard
    dash_response = client.get("/api/dashboard")
    players = dash_response.json()["players"]

    # Extract stats for specific players
    kamil = next(p for p in players if p["name"] == "Kamil")
    rafal = next(p for p in players if p["name"] == "Rafał")
    arek = next(p for p in players if p["name"] == "Arek")

    assert kamil["current_debt"] == 0.0, "Error! Treasurer received debt."
    assert rafal["current_debt"] == 0.0, "Error! Multisport user received debt."
    assert arek["current_debt"] == 30.0, (
        f"Error! Arek should have 30 PLN debt, got {arek['current_debt']} PLN."
    )

    # Attendance increases by 1 for everyone
    assert kamil["attendance_count"] == 1
    assert rafal["attendance_count"] == 1
    assert arek["attendance_count"] == 1


def test_debt_settlement() -> None:
    """Checks if the 'Mark as paid' button zeros out the debt."""
    client.post(
        "/api/sessions",
        json={
            "date_played": "2026-02-21",
            "total_cost": 100.0,
            "present_players": ["Krzychu"],
            "multisport_players": [],
        },
    )

    # Click "Settle"
    response = client.post("/api/players/Krzychu/settle")
    assert response.status_code == 200

    dash_response = client.get("/api/dashboard")
    krzychu = next(p for p in dash_response.json()["players"] if p["name"] == "Krzychu")
    assert krzychu["current_debt"] == 0.0
