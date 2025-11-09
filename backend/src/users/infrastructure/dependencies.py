from __future__ import annotations

from functools import lru_cache

from src.shared.database import connection_factory
from src.users.infrastructure.repositories.sqlite_user_repository import (
    SQLiteUserRepository,
)


@lru_cache(maxsize=1)
def get_user_repository() -> SQLiteUserRepository:
    return SQLiteUserRepository(connection_factory)


