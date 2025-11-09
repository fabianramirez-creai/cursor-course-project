from __future__ import annotations

import sqlite3
from contextlib import contextmanager
from datetime import datetime
from typing import Callable, Iterator, Optional

from src.users.application.dto.user_dto import UserCreateDTO, UserDTO, UserUpdateDTO
from src.users.application.interfaces.user_repository import UserRepository
from src.users.domain.entities.user import User
from src.users.domain.exceptions import InvalidUserDataError, UserNotFoundError

ConnectionFactory = Callable[[], sqlite3.Connection]


class SQLiteUserRepository(UserRepository):
    """
    SQLite implementation of the UserRepository port.
    """

    def __init__(self, connection_factory: ConnectionFactory) -> None:
        self._connection_factory = connection_factory

    def create_user(self, data: UserCreateDTO) -> UserDTO:
        user = data.to_entity()

        with self._transaction() as conn:
            try:
                cursor = conn.execute(
                    """
                    INSERT INTO users (email, hashed_password, full_name, is_active)
                    VALUES (?, ?, ?, ?)
                    """,
                    (
                        user.email,
                        user.hashed_password,
                        user.full_name,
                        1 if user.is_active else 0,
                    ),
                )
            except sqlite3.IntegrityError as exc:
                raise InvalidUserDataError("Email already exists") from exc

            user_id = cursor.lastrowid

        return self._get_by_field("id", user_id)

    def get_user_by_email(self, email: str) -> Optional[UserDTO]:
        row = self._fetch_one(
            """
            SELECT id, email, hashed_password, full_name, is_active, created_at, updated_at
            FROM users
            WHERE email = ?
            """,
            (email.strip().lower(),),
        )
        if row is None:
            return None
        return self._map_row_to_dto(row)

    def update_user(self, data: UserUpdateDTO) -> UserDTO:
        existing = self._get_by_field("id", data.user_id)

        fields: dict[str, object] = {}
        if data.full_name is not None:
            fields["full_name"] = data.full_name.strip() or None
        if data.hashed_password is not None:
            if len(data.hashed_password) < 20:
                raise InvalidUserDataError("Hashed password is invalid")
            fields["hashed_password"] = data.hashed_password
        if data.is_active is not None:
            fields["is_active"] = 1 if data.is_active else 0

        if not fields:
            return existing

        set_clause = ", ".join(f"{field} = ?" for field in fields)
        params = list(fields.values())
        params.append(data.user_id)

        with self._transaction() as conn:
            result = conn.execute(
                f"""
                UPDATE users
                SET {set_clause},
                    updated_at = CURRENT_TIMESTAMP
                WHERE id = ?
                """,
                params,
            )
            if result.rowcount == 0:
                raise UserNotFoundError(f"User with id={data.user_id} not found")

        return self._get_by_field("id", data.user_id)

    def _get_by_field(self, field: str, value: object) -> UserDTO:
        row = self._fetch_one(
            f"""
            SELECT id, email, hashed_password, full_name, is_active, created_at, updated_at
            FROM users
            WHERE {field} = ?
            """,
            (value,),
        )
        if row is None:
            raise UserNotFoundError(f"User with {field}={value} not found")
        return self._map_row_to_dto(row)

    def _map_row_to_dto(self, row: sqlite3.Row) -> UserDTO:
        return UserDTO(
            id=row["id"],
            email=row["email"],
            hashed_password=row["hashed_password"],
            full_name=row["full_name"],
            is_active=bool(row["is_active"]),
            created_at=self._parse_datetime(row["created_at"]),
            updated_at=self._parse_datetime(row["updated_at"]),
        )

    @staticmethod
    def _parse_datetime(value: object) -> Optional[datetime]:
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

    def _fetch_one(self, query: str, params: tuple) -> Optional[sqlite3.Row]:
        with self._connection() as conn:
            cursor = conn.execute(query, params)
            return cursor.fetchone()


