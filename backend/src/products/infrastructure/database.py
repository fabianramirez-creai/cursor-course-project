from __future__ import annotations

import sqlite3
from contextlib import contextmanager
from typing import Callable

PRODUCTS_SCHEMA = """
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price NUMERIC NOT NULL,
    stock INTEGER NOT NULL DEFAULT 0 CHECK (stock >= 0),
    category TEXT NOT NULL,
    description TEXT,
    is_active INTEGER NOT NULL DEFAULT 1,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
"""

CREATE_INDEXES = [
    "CREATE INDEX IF NOT EXISTS idx_products_category ON products(category)",
    "CREATE INDEX IF NOT EXISTS idx_products_is_active ON products(is_active)",
]

SAMPLE_DATA = [
    ("Laptop HP Pavilion", 899.99, 10, "Electronics", "High performance laptop perfect for work and entertainment"),
    ("iPhone 15 Pro", 999.99, 5, "Electronics", "Latest iPhone model with advanced camera system"),
    ("Coffee Maker Deluxe", 159.99, 15, "Home", "Premium coffee maker for the perfect morning brew"),
    ("Running Shoes Pro", 129.99, 20, "Sports", "Comfortable running shoes for professional athletes"),
    ("Wireless Headphones", 79.99, 25, "Electronics", "Premium sound quality with noise cancellation"),
    ("Smart Watch", 249.99, 12, "Electronics", "Track your fitness and stay connected"),
]


ConnectionFactory = Callable[[], sqlite3.Connection]


def init_products_schema(connection_factory: ConnectionFactory, insert_sample_data: bool = True) -> None:
    with _transaction(connection_factory) as conn:
        conn.execute(PRODUCTS_SCHEMA)
        for index_query in CREATE_INDEXES:
            conn.execute(index_query)

        if insert_sample_data:
            cursor = conn.execute("SELECT COUNT(*) FROM products")
            count = cursor.fetchone()[0]
            if count == 0:
                conn.executemany(
                    """
                    INSERT INTO products (name, price, stock, category, description)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    SAMPLE_DATA,
                )


@contextmanager
def _transaction(connection_factory: ConnectionFactory):
    conn = connection_factory()
    try:
        conn.execute("PRAGMA foreign_keys = ON")
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


