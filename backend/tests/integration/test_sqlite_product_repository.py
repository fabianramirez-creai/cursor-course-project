from __future__ import annotations

from decimal import Decimal

import pytest

from src.products.application.dto.product_dto import ProductCreateDTO, ProductUpdateDTO
from src.products.infrastructure.repositories.sqlite_product_repository import (
    SQLiteProductRepository,
)


def describe_sqlite_product_repository():
    @pytest.fixture
    def repository(product_repository: SQLiteProductRepository) -> SQLiteProductRepository:
        return product_repository

    def it_creates_and_fetches_product(repository):
        # Arrange
        create_dto = ProductCreateDTO(
            name="Desk Lamp",
            price=Decimal("49.99"),
            stock=20,
            category="Home",
            description="Adjustable desk lamp",
        )

        # Act
        created = repository.create(create_dto)
        fetched = repository.get_by_id(created.id)

        # Assert
        assert created.id is not None
        assert fetched.name == "Desk Lamp"
        assert fetched.price == Decimal("49.99")
        assert fetched.stock == 20
        assert fetched.category == "Home"

    def it_lists_products_with_filters(repository):
        # Arrange
        repository.create(
            ProductCreateDTO(
                name="Gaming Mouse",
                price=Decimal("79.99"),
                stock=15,
                category="Electronics",
                description="High precision mouse",
            )
        )
        repository.create(
            ProductCreateDTO(
                name="Office Chair",
                price=Decimal("199.99"),
                stock=5,
                category="Home",
                description="Ergonomic chair",
            )
        )

        # Act
        electronics = list(
            repository.list(category="Electronics", min_price=Decimal("50"), max_price=Decimal("100"))
        )

        # Assert
        assert len(electronics) == 1
        assert electronics[0].name == "Gaming Mouse"

    def it_updates_existing_product(repository):
        # Arrange
        created = repository.create(
            ProductCreateDTO(
                name="Bluetooth Speaker",
                price=Decimal("59.99"),
                stock=12,
                category="Electronics",
                description="Portable speaker",
            )
        )

        update_dto = ProductUpdateDTO(
            product_id=created.id,
            price=Decimal("49.99"),
            stock=10,
            description="Portable speaker with bass",
            is_active=True,
        )

        # Act
        updated = repository.update(update_dto)

        # Assert
        assert updated.price == Decimal("49.99")
        assert updated.stock == 10
        assert updated.description == "Portable speaker with bass"

    def it_soft_deletes_product(repository):
        # Arrange
        created = repository.create(
            ProductCreateDTO(
                name="Smart Bulb",
                price=Decimal("29.99"),
                stock=30,
                category="Electronics",
                description="WiFi enabled bulb",
            )
        )

        # Act
        repository.delete(created.id)
        products = list(repository.list())

        # Assert
        assert all(product.id != created.id for product in products)


