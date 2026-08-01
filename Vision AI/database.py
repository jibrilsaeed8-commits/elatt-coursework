
"""Database persistence layer for VisionGuard AI event log.

Manages SQLite database operations for recording detection events (motion,
faces, objects) with automatic schema migration support.
"""

from typing import Iterable
import sqlite3

import config


def connect() -> sqlite3.Connection:
    """Open connection to the event log database.
    
    Returns
    -------
    sqlite3.Connection
        Connection to the event log database.
    """
    return sqlite3.connect(config.DB_PATH)


def setup() -> None:
    """Initialize database schema, creating table and adding columns as needed."""
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        '''
        CREATE TABLE IF NOT EXISTS logs(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event TEXT,
            time TEXT
        )
        '''
    )

    # Schema migration: add 'details' column if it doesn't exist yet
    cur.execute("PRAGMA table_info(logs)")
    columns = [row[1] for row in cur.fetchall()]
    if "details" not in columns:
        cur.execute("ALTER TABLE logs ADD COLUMN details TEXT")

    conn.commit()
    conn.close()


def save_log(event: str, time: str, details: str | None = None) -> None:
    """Write a single event log entry to the database.
    
    Parameters
    ----------
    event : str
        Event type (e.g., "Motion Detected", "Face Detected").
    time : str
        ISO timestamp string (YYYY-MM-DD HH:MM:SS).
    details : str | None
        Optional JSON-encoded details about the event.
    """
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO logs(event, time, details) VALUES(?, ?, ?)",
        (event, time, details)
    )

    conn.commit()
    conn.close()


def save_logs_batch(rows: Iterable[tuple]) -> None:
    """Write an iterable of (event, time, details) tuples in a single transaction.
    
    Parameters
    ----------
    rows : Iterable[tuple]
        Iterable of (event: str, time: str, details: str | None) tuples.
    """
    conn = connect()
    cur = conn.cursor()

    cur.executemany(
        "INSERT INTO logs(event, time, details) VALUES(?, ?, ?)",
        rows
    )

    conn.commit()
    conn.close()


def get_logs(newest_first: bool = False) -> list:
    """Return all log rows.
    
    Parameters
    ----------
    newest_first : bool
        If True, return rows in DESC order (newest first). Default is ASC.
        
    Returns
    -------
    list
        List of log tuples (id, event, time, details).
    """
    conn = connect()
    cur = conn.cursor()

    order = "DESC" if newest_first else "ASC"
    cur.execute(f"SELECT * FROM logs ORDER BY id {order}")

    data = cur.fetchall()
    conn.close()

    return data


def clear_logs() -> int:
    """Delete every row from the logs table.
    
    Returns
    -------
    int
        Number of rows deleted.
    """
    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM logs")
    n = cur.fetchone()[0]

    cur.execute("DELETE FROM logs")

    conn.commit()
    conn.close()
    
    return n

    return n
