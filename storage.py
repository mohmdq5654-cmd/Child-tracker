"""Local storage for the child profile and the measurement history.

SQLite in a single file. It is deliberately boring: no server, no login, no
account.

What it survives: a browser refresh, a closed tab, a reconnect, and a restart
of the Streamlit server on the same machine.

What it does not survive: anything that wipes the disk. On Streamlit Community
Cloud every redeploy or reboot starts a fresh container, so the file goes with
it, and a GitHub Codespace rebuild does the same.

Who can see it: everyone who opens the app. There is one profile and no login,
so on a shared deployment the second parent to open the page sees the first
child's name, date of birth and measurements, and can edit or delete them. The
app says so on the profile screen. See README.md.
"""

from __future__ import annotations

import contextlib
import datetime as dt
import math
import os
import sqlite3

DEFAULT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "child_tracker.db")
DB_PATH = os.environ.get("CHILD_TRACKER_DB") or DEFAULT_PATH

# Plausibility limits, not medical limits: they exist to catch a typo (160 for
# 16.0, 60 cm for 6 months entered as 600) before it becomes a frightening
# z-score. They are deliberately wide.
MIN_WEIGHT_KG, MAX_WEIGHT_KG = 0.5, 150.0
MIN_HEIGHT_CM, MAX_HEIGHT_CM = 25.0, 220.0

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


@contextlib.contextmanager
def connect(path: str | None = None):
    """Open a connection, commit on success, always close.

    A fresh connection per call is right for Streamlit's threading, and closing
    it every time is what stops the process leaking file handles across reruns.
    WAL plus a busy timeout stops two tabs (or two visitors on a shared
    deployment) turning a simultaneous write into "database is locked".
    """
    target = path or DB_PATH
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    conn = sqlite3.connect(target, timeout=10.0)
    try:
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("PRAGMA journal_mode = WAL")
        conn.execute("PRAGMA busy_timeout = 5000")
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db(path: str | None = None) -> None:
    with connect(path) as conn:
        conn.executescript(SCHEMA)


def get_child(path: str | None = None) -> dict | None:
    with connect(path) as conn:
        row = conn.execute("SELECT * FROM child WHERE id = 1").fetchone()
    return dict(row) if row else None


def save_child(name: str, dob: dt.date, sex: str, path: str | None = None) -> None:
    """Create or update the single child profile."""
    name = (name or "").strip()
    if not name:
        raise ValueError("a child needs a name")
    if len(name) > 60:
        raise ValueError("that name is too long")
    if sex not in ("Boy", "Girl"):
        raise ValueError("sex must be Boy or Girl")
    if dob > dt.date.today():
        raise ValueError("the date of birth cannot be in the future")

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
            (name, dob.isoformat(), sex, now, now),
        )


def validate_measurement(
    measured_on: dt.date,
    weight_kg: float | None,
    height_cm: float | None,
    dob: dt.date | None = None,
) -> None:
    """Raise ValueError with a sentence a parent can act on."""
    if weight_kg is None and height_cm is None:
        raise ValueError("Enter a weight, a height, or both.")
    if measured_on > dt.date.today():
        raise ValueError("That date is in the future.")
    if dob is not None and measured_on < dob:
        raise ValueError("That date is before the child was born.")
    if weight_kg is not None:
        if not math.isfinite(weight_kg) or not (MIN_WEIGHT_KG <= weight_kg <= MAX_WEIGHT_KG):
            raise ValueError(
                f"Weight looks wrong: {weight_kg:g} kg. Enter kilograms between "
                f"{MIN_WEIGHT_KG:g} and {MAX_WEIGHT_KG:g} (16 kg, not 160)."
            )
    if height_cm is not None:
        if not math.isfinite(height_cm) or not (MIN_HEIGHT_CM <= height_cm <= MAX_HEIGHT_CM):
            raise ValueError(
                f"Height looks wrong: {height_cm:g} cm. Enter centimetres between "
                f"{MIN_HEIGHT_CM:g} and {MAX_HEIGHT_CM:g}."
            )


def add_measurement(
    child_id: int,
    measured_on: dt.date,
    weight_kg: float | None,
    height_cm: float | None,
    path: str | None = None,
    dob: dt.date | None = None,
) -> int:
    validate_measurement(measured_on, weight_kg, height_cm, dob)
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
