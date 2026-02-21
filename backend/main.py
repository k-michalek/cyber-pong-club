import json
import sqlite3
from typing import Any

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Ping Pong Dashboard API")

# Configure CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_FILE = "dashboard.db"


def init_db() -> None:
    """Initializes the SQLite database and creates necessary tables if they don't exist."""
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()

        # Players table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS players (
                name TEXT PRIMARY KEY,
                attendance_count INTEGER DEFAULT 0,
                current_debt REAL DEFAULT 0.0
            )
        """)

        # Extended sessions table for the History tab
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date_played TEXT,
                total_cost REAL,
                present_players TEXT,
                multisport_players TEXT,
                cost_per_person REAL
            )
        """)

        # Populate with default players if the table is empty
        cursor.execute("SELECT COUNT(*) FROM players")
        if cursor.fetchone()[0] == 0:
            default_players = [
                "Rafał",
                "Kamil",
                "Przemek",
                "Krzychu",
                "Mariusz",
                "Arek",
            ]
            for player in default_players:
                cursor.execute("INSERT INTO players (name) VALUES (?)", (player,))

        conn.commit()


init_db()


# DATA MODELS
class SessionCreate(BaseModel):
    date_played: str
    total_cost: float
    present_players: list[str]
    multisport_players: list[str]


class PlayerCreate(BaseModel):
    name: str


# ENDPOINTS

@app.get("/")
def read_root() -> dict[str, str]:
    """Root endpoint to check if the API is running."""
    return {
        "message": "🏓 Cyber Pong API is running! Go to /docs for the documentation."
    }


@app.get("/api/dashboard")
def get_dashboard_data() -> dict[str, Any]:
    """Returns aggregated data for the main UI dashboard."""
    with sqlite3.connect(DB_FILE) as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) as total_weeks FROM sessions")
        total_weeks = int(cursor.fetchone()["total_weeks"])

        cursor.execute("SELECT * FROM players ORDER BY current_debt DESC, name ASC")
        players = [dict(row) for row in cursor.fetchall()]

    total_debt = sum(float(player["current_debt"]) for player in players)

    # The treasurer (Kamil) is excluded from the debtors list and settled count
    # settled_count = len([p for p in players if float(p["current_debt"]) <= 0.01 and p["name"] != "Kamil"])
    # Lazy evaluation
    settled_count = sum(
        1 for p in players if float(p["current_debt"]) <= 0.01 and p["name"] != "Kamil"
    )
    total_debtors = len([p for p in players if p["name"] != "Kamil"])

    return {
        "summary": {
            "total_to_collect": round(total_debt, 2),
            "total_weeks": total_weeks,
            "settled_players": settled_count,
            "total_players": total_debtors,
        },
        "players": players,
    }


@app.post("/api/sessions")
def add_new_session(session: SessionCreate) -> dict[str, str]:
    """Calculates debts, saves the new session history, and updates player balances."""
    treasurer = "Kamil"

    # Who actually pays? Players who were present and do NOT have a Multisport card.
    normal_players = [
        p for p in session.present_players if p not in session.multisport_players
    ]

    if len(normal_players) == 0:
        cost_per_person = 0.0
    else:
        # Divide the total cost among "normal" paying players
        cost_per_person = session.total_cost / len(normal_players)

    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()

        # Save to history (serialize lists to JSON strings)
        cursor.execute(
            """INSERT INTO sessions 
            (date_played, total_cost, present_players, multisport_players, cost_per_person) 
            VALUES (?, ?, ?, ?, ?)""",
            (
                session.date_played,
                session.total_cost,
                json.dumps(session.present_players),
                json.dumps(session.multisport_players),
                cost_per_person,
            ),
        )

        for player_name in session.present_players:
            # Increment attendance for everyone present
            cursor.execute(
                "UPDATE players SET attendance_count = attendance_count + 1 WHERE name = ?",
                (player_name,),
            )

            # The treasurer and Multisport users do NOT accumulate debt
            if player_name in normal_players and player_name != treasurer:
                cursor.execute(
                    "UPDATE players SET current_debt = current_debt + ? WHERE name = ?",
                    (cost_per_person, player_name),
                )

        conn.commit()

    return {"status": "success"}


@app.post("/api/players/{player_name}/settle")
def settle_player_debt(player_name: str) -> dict[str, str]:
    """Zeros out the accumulated debt for a specific player."""
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE players SET current_debt = 0.0 WHERE name = ?", (player_name,)
        )
        conn.commit()
    return {"status": "success"}


@app.post("/api/players")
def add_player(player: PlayerCreate) -> dict[str, str]:
    """Adds a new player to the database."""
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT OR IGNORE INTO players (name) VALUES (?)", (player.name,)
        )
        conn.commit()
    return {"status": "success"}


@app.delete("/api/players/{player_name}")
def delete_player(player_name: str) -> dict[str, str]:
    """Deletes a player from the database."""
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM players WHERE name = ?", (player_name,))
        conn.commit()
    return {"status": "success"}


@app.get("/api/history")
def get_history() -> dict[str, list[dict[str, Any]]]:
    """Fetches all past sessions and parses JSON strings back into lists."""
    with sqlite3.connect(DB_FILE) as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM sessions ORDER BY id DESC")
        rows = cursor.fetchall()

        history = []
        for row in rows:
            history.append(
                {
                    "id": row["id"],
                    "date_played": row["date_played"],
                    "total_cost": row["total_cost"],
                    "cost_per_person": row["cost_per_person"],
                    "present_players": json.loads(row["present_players"]),
                    "multisport_players": json.loads(row["multisport_players"]),
                }
            )

        return {"history": history}
