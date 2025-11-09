from __future__ import annotations

from pathlib import Path
from typing import Callable, Iterator

import pytest
import sqlite3
from fastapi import FastAPI
from httpx import AsyncClient

from src.products.application.use_cases.create_product import (
    CreateProductUseCase,
)
from src.products.application.use_cases.delete_product import (
    DeleteProductUseCase,
)
from src.products.application.use_cases.get_product import GetProductUseCase
from src.products.application.use_cases.list_products import ListProductsUseCase
from src.products.application.use_cases.update_product import (
    UpdateProductUseCase,
)
from src.products.infrastructure.dependencies import (
    get_create_product_uc,
    get_delete_product_uc,
    get_get_product_uc,
    get_list_products_uc,
    get_update_product_uc,
)
from src.products.infrastructure.repositories.sqlite_product_repository import (
    SQLiteProductRepository,
)
from src.products.infrastructure.database import init_products_schema


@pytest.fixture
def temp_db_path(tmp_path: Path) -> Path:
    """Provides a temporary filesystem path for SQLite-backed tests."""
    return tmp_path / "test.db"


@pytest.fixture
def sqlite_connection_factory(temp_db_path: Path) -> Callable[[], sqlite3.Connection]:
    """
    Creates a factory that returns isolated SQLite connections.
    """

    def _factory() -> sqlite3.Connection:
        conn = sqlite3.connect(temp_db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        return conn

    return _factory


@pytest.fixture
def products_schema(sqlite_connection_factory: Callable[[], sqlite3.Connection]) -> None:
    """Initializes the products schema inside the temporary database."""
    init_products_schema(sqlite_connection_factory)


@pytest.fixture
def product_repository(
    sqlite_connection_factory: Callable[[], sqlite3.Connection],
    products_schema,
) -> SQLiteProductRepository:
    """Provides a SQLite-backed product repository for integration tests."""
    return SQLiteProductRepository(sqlite_connection_factory)


@pytest.fixture
def test_app(product_repository: SQLiteProductRepository) -> Iterator[FastAPI]:
    """
    FastAPI app fixture with dependency overrides using the test repository.
    """
    from main import app

    dependency_overrides = {
        get_list_products_uc: lambda: ListProductsUseCase(product_repository),
        get_get_product_uc: lambda: GetProductUseCase(product_repository),
        get_create_product_uc: lambda: CreateProductUseCase(product_repository),
        get_update_product_uc: lambda: UpdateProductUseCase(product_repository),
        get_delete_product_uc: lambda: DeleteProductUseCase(product_repository),
    }

    app.dependency_overrides.update(dependency_overrides)
    yield app
    app.dependency_overrides.clear()


@pytest.fixture
async def async_client(test_app: FastAPI) -> AsyncClient:
    """
    Async HTTP client bound to the FastAPI app for E2E tests.
    """
    async with AsyncClient(app=test_app, base_url="http://testserver") as client:
        yield client



