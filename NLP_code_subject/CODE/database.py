
# ================= DATABASE SYSTEM =================
# Handles SQLite interview storage

import sqlite3

DB = "interviews.db"

# Connect to database
def connect():
    return sqlite3.connect(DB)

# Create tables
def setup():

    conn = connect()
    cur = conn.cursor()

    # Store interview sessions
    cur.execute("""
    CREATE TABLE IF NOT EXISTS interviews(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        role TEXT,
        score INTEGER,
        feedback TEXT
    )
    """)

    conn.commit()
    conn.close()

# Save interview
def save_interview(role, score, feedback):

    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO interviews(role,score,feedback) VALUES(?,?,?)",
        (role, score, feedback)
    )

    conn.commit()
    conn.close()

# Load history
def get_history():

    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT * FROM interviews")

    data = cur.fetchall()

    conn.close()

    return data
