from __future__ import annotations

import os
import sqlite3
from pathlib import Path
from typing import Callable, Dict

DATABASE_FILENAME = os.getenv("DATABASE_FILENAME", "ecommerce.db")
DATABASE_PATH = Path(os.getenv("DATABASE_PATH", DATABASE_FILENAME)).resolve()


def get_database_path() -> Path:
    return DATABASE_PATH


def get_connection() -> sqlite3.Connection:
    """
    Provide a configured SQLite connection.
    """
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA journal_mode = WAL")
    conn.execute("PRAGMA synchronous = NORMAL")
    return conn


def connection_factory() -> sqlite3.Connection:
    return get_connection()


def init_db() -> None:
    """
    Initialize database schemas required by the application.
    """
    from src.products.infrastructure.database import init_products_schema
    from src.users.infrastructure.database import init_users_schema

    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    init_products_schema(connection_factory)
    init_users_schema(connection_factory)


def check_db_health() -> Dict[str, object]:
    try:
        with get_connection() as conn:
            cursor = conn.execute("SELECT COUNT(*) FROM products WHERE is_active = 1")
            active_products = cursor.fetchone()[0]
        return {
            "status": "healthy",
            "database_path": str(DATABASE_PATH),
            "active_products": active_products,
        }
    except Exception as exc:  # pragma: no cover - diagnostics
        return {
            "status": "unhealthy",
            "database_path": str(DATABASE_PATH),
            "error": str(exc),
        }


def reset_database() -> None:
    if DATABASE_PATH.exists():
        DATABASE_PATH.unlink()
    init_db()

