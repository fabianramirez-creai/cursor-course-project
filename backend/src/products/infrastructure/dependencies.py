from __future__ import annotations

from functools import lru_cache

from src.products.application.use_cases.create_product import CreateProductUseCase
from src.products.application.use_cases.delete_product import DeleteProductUseCase
from src.products.application.use_cases.get_product import GetProductUseCase
from src.products.application.use_cases.list_products import ListProductsUseCase
from src.products.application.use_cases.update_product import UpdateProductUseCase
from src.products.infrastructure.repositories.sqlite_product_repository import (
    SQLiteProductRepository,
)
from src.shared.database import connection_factory


@lru_cache(maxsize=1)
def get_product_repository() -> SQLiteProductRepository:
    return SQLiteProductRepository(connection_factory)


def get_list_products_uc() -> ListProductsUseCase:
    return ListProductsUseCase(get_product_repository())


def get_get_product_uc() -> GetProductUseCase:
    return GetProductUseCase(get_product_repository())


def get_create_product_uc() -> CreateProductUseCase:
    return CreateProductUseCase(get_product_repository())


def get_update_product_uc() -> UpdateProductUseCase:
    return UpdateProductUseCase(get_product_repository())


def get_delete_product_uc() -> DeleteProductUseCase:
    return DeleteProductUseCase(get_product_repository())


