import os
import shutil
from datetime import datetime


def make_backup() -> None:
    """Creates a timestamped backup of the SQLite database."""
    db_file = "dashboard.db"
    backup_folder = "backups"

    if not os.path.exists(db_file):
        print(
            f"❌ Error: Database file '{db_file}' not found. Has any session been played yet?"
        )
        return

    os.makedirs(backup_folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    backup_filename = os.path.join(backup_folder, f"dashboard_backup_{timestamp}.db")

    try:
        shutil.copy2(db_file, backup_filename)
        print("✅ Success! Database backup created.")
        print(f"📁 Saved as: {backup_filename}")
    except Exception as e:
        print(f"❌ An error occurred during backup: {e}")


if __name__ == "__main__":
    print("🏓 Starting Cyber Pong API backup system...")
    make_backup()
