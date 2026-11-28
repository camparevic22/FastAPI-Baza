import os
import sqlite3

DB_PATH = os.getenv("DB_PATH", "ideas.db")

def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn 

def init_db() -> None:
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS ideas (
                id              INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name    TEXT    NOT NULL,
                area            TEXT    NOT NULL,
                text            TEXT    NOT NULL,
                source          TEXT    NOT NULL DEFAULT 'human' CHECK (source IN ('human', 'ai')),
                votes           INTEGER NOT NULL DEFAULT 0,
                created_at      TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

def get_idea(idea_id: int) -> dict | None:
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM ideas WHERE id = ?", (idea_id,)).fetchone()
    return dict(row) if row else None

def create_ideas(student_name: str, area: str, text: str, source: str = "human") -> dict:
    with get_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO ideas (student_name, area, text, source) VALUES(?, ?, ?, ?)", 
            (student_name, area, text, source)
        )
        new_id = cursor.lastrowid
    return get_idea(new_id)

def list_ideas() -> list[dict]:
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM ideas ORDER BY id DESC").fetchall()
    return [dict(row) for row in rows]
