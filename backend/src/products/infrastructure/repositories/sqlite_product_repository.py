from __future__ import annotations

from contextlib import contextmanager
from decimal import Decimal
from datetime import datetime
from typing import Callable, Iterable, Iterator, Optional

import sqlite3

from src.products.application.dto.product_dto import (
    ProductCreateDTO,
    ProductDTO,
    ProductUpdateDTO,
)
from src.products.application.interfaces.product_repository import ProductRepository
from src.products.domain.exceptions import ProductNotFoundError
from src.products.domain.value_objects.price import Price


ConnectionFactory = Callable[[], sqlite3.Connection]


class SQLiteProductRepository(ProductRepository):
    """SQLite-based implementation of the ProductRepository interface."""

    def __init__(self, connection_factory: ConnectionFactory) -> None:
        self._connection_factory = connection_factory

    def list(
        self,
        *,
        category: Optional[str] = None,
        min_price: Optional[Decimal] = None,
        max_price: Optional[Decimal] = None,
        search: Optional[str] = None,
        limit: int = 20,
        offset: int = 0,
    ) -> Iterable[ProductDTO]:
        query = [
            "SELECT id, name, price, stock, category, description, is_active, created_at, updated_at",
            "FROM products",
            "WHERE is_active = 1",
        ]
        params: list = []

        if category:
            query.append("AND category = ?")
            params.append(category)

        if min_price is not None:
            query.append("AND price >= ?")
            params.append(float(min_price))

        if max_price is not None:
            query.append("AND price <= ?")
            params.append(float(max_price))

        if search:
            query.append("AND name LIKE ?")
            params.append(f"%{search}%")

        query.append("ORDER BY created_at DESC")
        query.append("LIMIT ? OFFSET ?")
        params.extend([limit, offset])

        rows = self._fetch_all(" ".join(query), params)
        return [self._map_row_to_dto(row) for row in rows]

    def get_by_id(self, product_id: int) -> ProductDTO:
        row = self._fetch_one(
            """
            SELECT id, name, price, stock, category, description, is_active, created_at, updated_at
            FROM products
            WHERE id = ?
            """,
            (product_id,),
        )
        if row is None:
            raise ProductNotFoundError(f"Product with id={product_id} not found")
        return self._map_row_to_dto(row)

    def create(self, product: ProductCreateDTO) -> ProductDTO:
        entity = product.to_entity()
        with self._transaction() as conn:
            cursor = conn.execute(
                """
                INSERT INTO products (name, price, stock, category, description, is_active)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    entity.name,
                    float(entity.price.amount),
                    entity.stock,
                    entity.category,
                    entity.description,
                    1 if entity.is_active else 0,
                ),
            )
            product_id = cursor.lastrowid

        return self.get_by_id(product_id)

    def update(self, update_data: ProductUpdateDTO) -> ProductDTO:
        existing = self.get_by_id(update_data.product_id)

        updates: dict[str, object] = {}
        if update_data.name is not None:
            updates["name"] = update_data.name.strip()
        if update_data.price is not None:
            updates["price"] = float(Price(update_data.price, update_data.currency).amount)
        if update_data.stock is not None:
            if update_data.stock < 0:
                raise ValueError("Stock cannot be negative")
            updates["stock"] = update_data.stock
        if update_data.category is not None:
            updates["category"] = update_data.category.strip()
        if update_data.description is not None:
            cleaned_description = update_data.description.strip() or None
            updates["description"] = cleaned_description
        if update_data.is_active is not None:
            updates["is_active"] = 1 if update_data.is_active else 0

        if not updates:
            return existing

        set_clause = ", ".join(f"{field} = ?" for field in updates.keys())
        params = list(updates.values())
        params.append(update_data.product_id)

        with self._transaction() as conn:
            result = conn.execute(
                f"""
                UPDATE products
                SET {set_clause},
                    updated_at = CURRENT_TIMESTAMP
                WHERE id = ?
                """,
                params,
            )
            if result.rowcount == 0:
                raise ProductNotFoundError(f"Product with id={update_data.product_id} not found")

        return self.get_by_id(update_data.product_id)

    def delete(self, product_id: int) -> None:
        with self._transaction() as conn:
            result = conn.execute(
                """
                UPDATE products
                SET is_active = 0,
                    updated_at = CURRENT_TIMESTAMP
                WHERE id = ? AND is_active = 1
                """,
                (product_id,),
            )
            if result.rowcount == 0:
                raise ProductNotFoundError(f"Product with id={product_id} not found or already inactive")

    def _map_row_to_dto(self, row: sqlite3.Row) -> ProductDTO:
        return ProductDTO(
            id=row["id"],
            name=row["name"],
            price=Decimal(str(row["price"])),
            stock=row["stock"],
            category=row["category"],
            description=row["description"],
            is_active=bool(row["is_active"]),
            created_at=self._parse_timestamp(row["created_at"]),
            updated_at=self._parse_timestamp(row["updated_at"]),
            currency="USD",
        )

    @staticmethod
    def _parse_timestamp(value: object) -> Optional[datetime]:
        if value is None:
            return None
        if isinstance(value, datetime):
            return value
        try:
            return datetime.fromisoformat(str(value))
        except ValueError:
            return None

    @contextmanager
    def _connection(self) -> Iterator[sqlite3.Connection]:
        conn = self._connection_factory()
        try:
            conn.row_factory = sqlite3.Row
            yield conn
        finally:
            conn.close()

    @contextmanager
    def _transaction(self) -> Iterator[sqlite3.Connection]:
        with self._connection() as conn:
            try:
                yield conn
                conn.commit()
            except Exception:
                conn.rollback()
                raise

    def _fetch_one(self, query: str, params: Iterable) -> Optional[sqlite3.Row]:
        with self._connection() as conn:
            cursor = conn.execute(query, params)
            return cursor.fetchone()

    def _fetch_all(self, query: str, params: Iterable) -> list[sqlite3.Row]:
        with self._connection() as conn:
            cursor = conn.execute(query, params)
            return cursor.fetchall()


