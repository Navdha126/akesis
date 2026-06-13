# db.py — stores daily entries and retrieves recent history for trend analysis
import sqlite3
import os
from datetime import datetime

_DB_PATH = os.path.join(os.path.dirname(__file__), "akesis_history.db")

def _connect():
    return sqlite3.connect(_DB_PATH)

def init_db():
    conn = _connect()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS daily_entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            psychological REAL,
            physiological REAL,
            behavioral REAL,
            final_score REAL,
            risk_level TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_entry(psych, phys, behav, final, level):
    conn = _connect()
    conn.execute(
        "INSERT INTO daily_entries (timestamp, psychological, physiological, behavioral, final_score, risk_level) VALUES (?, ?, ?, ?, ?, ?)",
        (datetime.now().isoformat(), psych, phys, behav, final, level)
    )
    conn.commit()
    conn.close()

def get_recent_entries(limit=7):
    conn = _connect()
    rows = conn.execute(
        "SELECT psychological, physiological, behavioral, final_score FROM daily_entries ORDER BY id DESC LIMIT ?",
        (limit,)
    ).fetchall()
    conn.close()
    return list(reversed(rows))  # oldest-first for trend slope