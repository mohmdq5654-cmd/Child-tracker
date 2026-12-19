"""Local storage for the child profile and the measurement history.

SQLite in a single file. It is deliberately boring: no server, no login, no
account. It survives a browser refresh, a reconnect and a server restart on the
same machine.

It does NOT survive anything that wipes the disk. On Streamlit Community Cloud
every redeploy or reboot of the app starts from a fresh container, so the file
goes with it, and a GitHub Codespace rebuild does the same. If the data has to
outlive the machine, point CHILD_TRACKER_DB at a path on a mounted volume, or
replace this module with a hosted database. See README.md.
"""

from __future__ import annotations

import datetime as dt
import os
import sqlite3

DEFAULT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "child_tracker.db")
DB_PATH = os.environ.get("CHILD_TRACKER_DB") or DEFAULT_PATH

SCHEMA = """
CREATE TABLE IF NOT EXISTS child (
    id          INTEGER PRIMARY KEY CHECK (id = 1),
    name        TEXT    NOT NULL,
    dob         TEXT    NOT NULL,           -- ISO date, YYYY-MM-DD
    sex         TEXT    NOT NULL CHECK (sex IN ('Boy', 'Girl')),
    created_at  TEXT    NOT NULL,
    updated_at  TEXT    NOT NULL
);

CREATE TABLE IF NOT EXISTS measurement (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    child_id    INTEGER NOT NULL REFERENCES child(id) ON DELETE CASCADE,
    measured_on TEXT    NOT NULL,           -- ISO date, YYYY-MM-DD
    weight_kg   REAL,
    height_cm   REAL,
    created_at  TEXT    NOT NULL,
    CHECK (weight_kg IS NOT NULL OR height_cm IS NOT NULL)
);

CREATE INDEX IF NOT EXISTS idx_measurement_child_date
    ON measurement (child_id, measured_on);
"""


def connect(path: str | None = None) -> sqlite3.Connection:
    target = path or DB_PATH
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    conn = sqlite3.connect(target)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db(path: str | None = None) -> None:
    with connect(path) as conn:
        conn.executescript(SCHEMA)


def get_child(path: str | None = None) -> dict | None:
    with connect(path) as conn:
        row = conn.execute("SELECT * FROM child WHERE id = 1").fetchone()
    return dict(row) if row else None


def save_child(name: str, dob: dt.date, sex: str, path: str | None = None) -> None:
    """Create or update the single child profile."""
    now = dt.datetime.now().isoformat(timespec="seconds")
    with connect(path) as conn:
        conn.execute(
            """
            INSERT INTO child (id, name, dob, sex, created_at, updated_at)
            VALUES (1, ?, ?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                name = excluded.name,
                dob = excluded.dob,
                sex = excluded.sex,
                updated_at = excluded.updated_at
            """,
            (name.strip(), dob.isoformat(), sex, now, now),
        )


def add_measurement(
    child_id: int,
    measured_on: dt.date,
    weight_kg: float | None,
    height_cm: float | None,
    path: str | None = None,
) -> int:
    if weight_kg is None and height_cm is None:
        raise ValueError("a measurement needs a weight, a height, or both")
    now = dt.datetime.now().isoformat(timespec="seconds")
    with connect(path) as conn:
        cur = conn.execute(
            """
            INSERT INTO measurement (child_id, measured_on, weight_kg, height_cm, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (child_id, measured_on.isoformat(), weight_kg, height_cm, now),
        )
        return int(cur.lastrowid)


def measurements(child_id: int, path: str | None = None) -> list[dict]:
    with connect(path) as conn:
        rows = conn.execute(
            """
            SELECT * FROM measurement
            WHERE child_id = ?
            ORDER BY measured_on ASC, id ASC
            """,
            (child_id,),
        ).fetchall()
    return [dict(r) for r in rows]


def delete_measurement(measurement_id: int, path: str | None = None) -> None:
    with connect(path) as conn:
        conn.execute("DELETE FROM measurement WHERE id = ?", (measurement_id,))


def clear_all(path: str | None = None) -> None:
    with connect(path) as conn:
        conn.execute("DELETE FROM measurement")
        conn.execute("DELETE FROM child")
