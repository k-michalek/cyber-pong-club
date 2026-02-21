# 🏓 Cyber Pong Club - Sports Billing & Management System

A modern, Full-Stack application originally designed to manage a local table tennis club, but fully adaptable to any recreational sports group (football, squash, basketball). It automates financial settlements, tracks player attendance, assigns ranks, and features a unique retro-cyberpunk UI with 8-bit Web Audio API sound effects.

*Looking for the Polish version? Check [README_pl.md](README_pl.md).*

![Version](https://img.shields.io/badge/version-1.0-blue.svg)
![Stack](https://img.shields.io/badge/stack-React%20%7C%20Python%20%7C%20FastAPI%20%7C%20SQLite-magenta.svg)
![Tooling](https://img.shields.io/badge/tooling-uv%20%7C%20Ruff%20%7C%20Mypy-FFD43B.svg)

## 🌟 Features
* **Session Management:** Log match dates, total costs, and player attendance (including corporate sports cards like Multisport).
* **Automated Billing:** Smart algorithm that divides table costs only among paying players.
* **Attendance & Ranking System:** Dynamically calculates attendance percentages and assigns titles (from *Ghost* 👻 to *Legend* 🏆).
* **Retro Audio Engine:** Built-in mini-synthesizer using the Web Audio API for classic 8-bit sound effects.

https://github.com/user-attachments/assets/1aa26bd5-006e-435c-b734-ffde3ad0e164


## 🛠️ Tech Stack
* **Frontend:** `React 18`, `Vite`, `Tailwind CSS`, `Lucide React`
* **Backend:** `Python 3.10+`, `FastAPI`, `SQLite3`
* **Tooling:** `uv` (lightning-fast package manager), `Ruff` (linter & formatter), `Mypy` (static type checking)

---

## 🚀 Local Development

Prerequisites: Node.js and the [uv](https://github.com/astral-sh/uv) Python package manager.

### 1. Running the Backend (Python)
```bash
cd backend
# uv will automatically handle dependencies and run the server in an isolated environment
uv run uvicorn main:app --reload
```
*Backend runs at: http://localhost:8000*

### 2. Running the Frontend (React)
Open a new terminal window:
```bash
cd frontend
npm install
npm run dev
```
*Frontend runs at: http://localhost:5173*

---

## 💾 Backups
The backend includes a script for automatic SQLite database backups:
```bash
cd backend
uv run backup.py
```
*It is recommended to run this script via `cron` in production environments.*
