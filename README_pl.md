# 🏓 Cyber Pong Club - System Rozliczeń (Cyberpunk Edition)

Nowoczesna aplikacja Full-Stack do zarządzania klubem tenisa stołowego. Automatyzuje rozliczenia finansowe, śledzi frekwencję graczy, nadaje rangi i oferuje retro-klimatyczny interfejs z efektami dźwiękowymi z epoki 8-bit.

![Version](https://img.shields.io/badge/version-1.0-blue.svg)
![Stack](https://img.shields.io/badge/stack-React%20%7C%20Python%20%7C%20FastAPI%20%7C%20SQLite-magenta.svg)
![Tooling](https://img.shields.io/badge/tooling-uv%20%7C%20Ruff%20%7C%20Mypy-FFD43B.svg)

## 🌟 Funkcjonalności
* **Zarządzanie sesjami:** Rejestracja gier, kosztów i obecności (z uwzględnieniem kart Multisport).
* **Automatyczne rozliczenia:** Algorytm dzielący koszty tylko na graczy bez zniżek.
* **System Frekwencji i Rang:** Dynamiczne wyliczanie % obecności i przyznawanie tytułów (od *Ducha* 👻 do *Legendy* 🏆).
* **Efekty Audio:** Wbudowany w przeglądarkę mini-syntezator (Web Audio API).

## 🛠️ Stack Technologiczny
* **Frontend:** `React 18`, `Vite`, `Tailwind CSS`, `Lucide React`
* **Backend:** `Python 3.10+`, `FastAPI`, `SQLite3`
* **DevOps/Tooling:** `uv` (zarządzanie zależnościami), `Ruff` (linter/formatter), `Mypy` (statyczne typowanie)

---

## 🚀 Uruchomienie lokalne

Wymagania: Node.js oraz menedżer pakietów Pythona [uv](https://github.com/astral-sh/uv).

### 1. Uruchomienie Backendu (Python)
```bash
cd backend
# uv automatycznie pobierze zależności i uruchomi serwer w izolowanym środowisku
uv run uvicorn main:app --reload
```
*Backend działa pod adresem: http://localhost:8000*

### 2. Uruchomienie Frontendu (React)
Otwórz nowy terminal:
```bash
cd frontend
npm install
npm run dev
```
*Frontend działa pod adresem: http://localhost:5173*

---

## 💾 Backupy
Aplikacja posiada wbudowany skrypt do tworzenia kopii zapasowych bazy SQLite:
```bash
cd backend
uv run backup.py
```