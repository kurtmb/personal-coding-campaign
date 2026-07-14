"""SQLite persistence for sessions, messages, and feedback summaries.

Stores everything locally so the ChatGPT-style left panel can list past
sessions and reload their transcripts and summaries.
"""

import sqlite3
from datetime import UTC, datetime

from . import config

_SCHEMA = """
CREATE TABLE IF NOT EXISTS sessions (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    scenario_id  TEXT NOT NULL,
    title        TEXT NOT NULL,
    created_at   TEXT NOT NULL,
    ended_at     TEXT,
    goal_reached INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS messages (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id  INTEGER NOT NULL REFERENCES sessions(id) ON DELETE CASCADE,
    role        TEXT NOT NULL,          -- 'assistant' or 'user'
    kanji       TEXT NOT NULL DEFAULT '',
    hiragana    TEXT NOT NULL DEFAULT '',
    english     TEXT NOT NULL DEFAULT '',
    goal_note   TEXT NOT NULL DEFAULT '',
    created_at  TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS summaries (
    session_id  INTEGER PRIMARY KEY REFERENCES sessions(id) ON DELETE CASCADE,
    content     TEXT NOT NULL,
    created_at  TEXT NOT NULL
);
"""


def _now() -> str:
    return datetime.now(UTC).isoformat()


def _connect() -> sqlite3.Connection:
    conn = sqlite3.connect(config.DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db() -> None:
    with _connect() as conn:
        conn.executescript(_SCHEMA)


# --- sessions ---------------------------------------------------------------

def create_session(scenario_id: str, title: str) -> int:
    with _connect() as conn:
        cur = conn.execute(
            "INSERT INTO sessions (scenario_id, title, created_at) VALUES (?, ?, ?)",
            (scenario_id, title, _now()),
        )
        return int(cur.lastrowid)


def list_sessions() -> list[dict]:
    with _connect() as conn:
        rows = conn.execute(
            "SELECT * FROM sessions ORDER BY created_at DESC"
        ).fetchall()
        return [dict(r) for r in rows]


def get_session(session_id: int) -> dict | None:
    with _connect() as conn:
        row = conn.execute(
            "SELECT * FROM sessions WHERE id = ?", (session_id,)
        ).fetchone()
        return dict(row) if row else None


def set_goal_reached(session_id: int, reached: bool = True) -> None:
    with _connect() as conn:
        conn.execute(
            "UPDATE sessions SET goal_reached = ? WHERE id = ?",
            (1 if reached else 0, session_id),
        )


def end_session(session_id: int) -> None:
    with _connect() as conn:
        conn.execute(
            "UPDATE sessions SET ended_at = ? WHERE id = ?", (_now(), session_id)
        )


# --- messages ---------------------------------------------------------------

def add_message(
    session_id: int,
    role: str,
    kanji: str = "",
    hiragana: str = "",
    english: str = "",
    goal_note: str = "",
) -> int:
    with _connect() as conn:
        cur = conn.execute(
            """INSERT INTO messages
               (session_id, role, kanji, hiragana, english, goal_note, created_at)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (session_id, role, kanji, hiragana, english, goal_note, _now()),
        )
        return int(cur.lastrowid)


def get_messages(session_id: int) -> list[dict]:
    with _connect() as conn:
        rows = conn.execute(
            "SELECT * FROM messages WHERE session_id = ? ORDER BY id ASC",
            (session_id,),
        ).fetchall()
        return [dict(r) for r in rows]


# --- summaries --------------------------------------------------------------

def save_summary(session_id: int, content: str) -> None:
    with _connect() as conn:
        conn.execute(
            """INSERT INTO summaries (session_id, content, created_at)
               VALUES (?, ?, ?)
               ON CONFLICT(session_id) DO UPDATE SET content = excluded.content,
                                                      created_at = excluded.created_at""",
            (session_id, content, _now()),
        )


def get_summary(session_id: int) -> dict | None:
    with _connect() as conn:
        row = conn.execute(
            "SELECT * FROM summaries WHERE session_id = ?", (session_id,)
        ).fetchone()
        return dict(row) if row else None
