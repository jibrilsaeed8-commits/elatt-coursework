# ================= DATABASE SYSTEM =================
# SQLite storage for completed interviews. The schema captures the
# NLP signals produced by ai_engine so we can run later analysis.

import sqlite3

DB = "interviews.db"


def connect():
    return sqlite3.connect(DB)


def setup():
    conn = connect()
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS interviews(
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            role      TEXT,
            score     INTEGER,
            feedback  TEXT,
            avg_sim   REAL,
            avg_flesch REAL,
            created   TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    conn.commit()
    conn.close()


def save_interview(role, score, feedback, avg_sim=0.0, avg_flesch=0.0):
    conn = connect()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO interviews(role, score, feedback, avg_sim, avg_flesch)
        VALUES (?, ?, ?, ?, ?)
        """,
        (role, score, feedback, avg_sim, avg_flesch),
    )
    conn.commit()
    conn.close()


def get_history():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT id, role, score, feedback FROM interviews ORDER BY id")
    rows = cur.fetchall()
    conn.close()
    return rows
