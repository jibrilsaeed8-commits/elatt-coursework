"""
Tests for database.py — all use isolated in-memory (or tmp_path) DBs.
The real visionguard.db is never touched.
"""
import sqlite3
import pytest
import config
import database


@pytest.fixture(autouse=True)
def isolated_db(monkeypatch, tmp_path):
    """
    Redirect every test to its own fresh SQLite DB so the real
    visionguard.db is never touched and tests are fully isolated.
    We use a file-based tmp_path DB (not ':memory:') so that each
    connect() call inside database.py opens the *same* DB file.
    """
    db_file = str(tmp_path / "test.db")
    monkeypatch.setattr(config, "DB_PATH", db_file)
    yield db_file


# ---------------------------------------------------------------------------
# setup() — fresh DB
# ---------------------------------------------------------------------------

def test_setup_creates_table_with_correct_columns(isolated_db):
    """setup() on a fresh DB must create logs with id, event, time, details."""
    database.setup()

    conn = sqlite3.connect(isolated_db)
    cur = conn.cursor()
    cur.execute("PRAGMA table_info(logs)")
    col_names = [row[1] for row in cur.fetchall()]
    conn.close()

    assert col_names == ["id", "event", "time", "details"]


def test_setup_is_idempotent(isolated_db):
    """Calling setup() twice must not raise and must leave the table intact."""
    database.setup()
    database.setup()  # second call — must not error

    conn = sqlite3.connect(isolated_db)
    cur = conn.cursor()
    cur.execute("PRAGMA table_info(logs)")
    col_names = [row[1] for row in cur.fetchall()]
    conn.close()

    assert col_names == ["id", "event", "time", "details"]


# ---------------------------------------------------------------------------
# Schema-migration path: old DB (id, event, time only)
# ---------------------------------------------------------------------------

def test_setup_migrates_old_schema_preserving_rows(isolated_db):
    """
    Create a DB with the OLD schema (no details column), insert rows,
    then call setup() — rows are preserved and details column is added (NULL).
    """
    # Build old-style DB manually
    conn = sqlite3.connect(isolated_db)
    conn.execute(
        "CREATE TABLE logs(id INTEGER PRIMARY KEY AUTOINCREMENT, event TEXT, time TEXT)"
    )
    conn.execute("INSERT INTO logs(event, time) VALUES('Motion Detected', '2024-01-01 00:00:00')")
    conn.execute("INSERT INTO logs(event, time) VALUES('Face Detected',   '2024-01-01 00:01:00')")
    conn.commit()
    conn.close()

    # Now run setup() — it should migrate without error
    database.setup()

    conn = sqlite3.connect(isolated_db)
    cur = conn.cursor()

    # Column exists
    cur.execute("PRAGMA table_info(logs)")
    col_names = [row[1] for row in cur.fetchall()]
    assert "details" in col_names

    # Old rows are still there
    cur.execute("SELECT event, time, details FROM logs ORDER BY id")
    rows = cur.fetchall()
    conn.close()

    assert len(rows) == 2
    assert rows[0] == ("Motion Detected", "2024-01-01 00:00:00", None)
    assert rows[1] == ("Face Detected",   "2024-01-01 00:01:00", None)


# ---------------------------------------------------------------------------
# save_log round-trips
# ---------------------------------------------------------------------------

def test_save_log_without_details(isolated_db):
    """save_log(event, time) stores a row with details=None."""
    database.setup()
    database.save_log("Motion Detected", "2024-06-01 10:00:00")

    rows = database.get_logs()
    assert len(rows) == 1
    # Row layout: (id, event, time, details)
    _id, event, time, details = rows[0]
    assert event == "Motion Detected"
    assert time == "2024-06-01 10:00:00"
    assert details is None


def test_save_log_with_details(isolated_db):
    """save_log(event, time, details='x') stores a row with details='x'."""
    database.setup()
    database.save_log("Face Detected", "2024-06-01 10:05:00", details="confidence=0.95")

    rows = database.get_logs()
    assert len(rows) == 1
    _id, event, time, details = rows[0]
    assert event == "Face Detected"
    assert details == "confidence=0.95"


def test_save_log_backward_compat_positional(isolated_db):
    """Old callers that pass (event, time) positionally still work."""
    database.setup()
    database.save_log("Alert", "2024-06-01 12:00:00")
    rows = database.get_logs()
    assert len(rows) == 1
    assert rows[0][1] == "Alert"   # row[1] is event — analytics.py relies on this index


# ---------------------------------------------------------------------------
# save_logs_batch
# ---------------------------------------------------------------------------

def test_save_logs_batch_writes_all_rows(isolated_db):
    """save_logs_batch writes every row and they all appear in get_logs()."""
    database.setup()

    batch = [
        ("Motion Detected", "2024-06-01 09:00:00", None),
        ("Face Detected",   "2024-06-01 09:01:00", "confidence=0.80"),
        ("Alert",           "2024-06-01 09:02:00", "zone=A"),
    ]
    database.save_logs_batch(batch)

    rows = database.get_logs()
    assert len(rows) == 3

    # Verify content of all three rows (strip the auto-increment id)
    stored = [(r[1], r[2], r[3]) for r in rows]
    assert stored == batch


def test_save_logs_batch_single_transaction(isolated_db, monkeypatch):
    """
    Verify batch runs in a single transaction by monkeypatching commit to
    count calls — there should be exactly one commit for the whole batch.
    """
    database.setup()

    commit_calls = []
    real_connect = database.connect

    class TrackingConn:
        def __init__(self, inner):
            self._inner = inner

        def cursor(self):
            return self._inner.cursor()

        def commit(self):
            commit_calls.append(1)
            return self._inner.commit()

        def close(self):
            return self._inner.close()

        def executemany(self, sql, params):
            return self._inner.executemany(sql, params)

    def patched_connect():
        return TrackingConn(real_connect())

    monkeypatch.setattr(database, "connect", patched_connect)

    batch = [
        ("Motion Detected", "2024-06-01 09:00:00", None),
        ("Face Detected",   "2024-06-01 09:01:00", "x"),
        ("Alert",           "2024-06-01 09:02:00", "y"),
    ]
    database.save_logs_batch(batch)

    assert commit_calls == [1], f"Expected 1 commit, got {len(commit_calls)}"


# ---------------------------------------------------------------------------
# analytics.py row-index stability
# ---------------------------------------------------------------------------

def test_get_logs_row_index_1_is_event(isolated_db):
    """
    analytics.py reads row[1] as the event name.
    Confirm the column order is (id, event, time, details) after migration.
    """
    database.setup()
    database.save_log("Motion Detected", "2024-06-01 08:00:00")
    database.save_log("Face Detected",   "2024-06-01 08:01:00")

    rows = database.get_logs()
    events = [r[1] for r in rows]
    assert "Motion Detected" in events
    assert "Face Detected" in events
