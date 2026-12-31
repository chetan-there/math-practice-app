import sqlite3
from contextlib import contextmanager
from pathlib import Path

DB_PATH = Path(__file__).with_name("app.db")


@contextmanager
def connect():
    conn = sqlite3.connect(DB_PATH)
    try:
        with conn:  # commits on success, rolls back on error
            yield conn
    finally:
        conn.close()


def init_db():
    with connect() as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS questions ("
            "id INTEGER PRIMARY KEY, answer TEXT NOT NULL, "
            "workout_id TEXT, answered INTEGER NOT NULL DEFAULT 0)"
        )
        conn.execute("CREATE TABLE IF NOT EXISTS days (day TEXT PRIMARY KEY)")
