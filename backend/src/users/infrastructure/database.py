from __future__ import annotations

import sqlite3
from typing import Callable

ConnectionFactory = Callable[[], sqlite3.Connection]

USERS_SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT NOT NULL UNIQUE,
    hashed_password TEXT NOT NULL,
    full_name TEXT,
    is_active INTEGER NOT NULL DEFAULT 1,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
"""

USERS_INDEXES = [
    "CREATE INDEX IF NOT EXISTS idx_users_email ON users(email)",
    "CREATE INDEX IF NOT EXISTS idx_users_active ON users(is_active)",
]


def init_users_schema(connection_factory: ConnectionFactory) -> None:
    with connection_factory() as conn:
        try:
            conn.execute("PRAGMA foreign_keys = ON")
            conn.execute(USERS_SCHEMA)
            for statement in USERS_INDEXES:
                conn.execute(statement)
            conn.commit()
        except Exception:
            conn.rollback()
            raise


