from __future__ import annotations

from datetime import datetime
from decimal import Decimal

import pytest

from src.products.application.dto.product_dto import (
    ProductCreateDTO,
    ProductDTO,
    ProductUpdateDTO,
)
from src.products.application.use_cases.create_product import (
    CreateProductCommand,
    CreateProductUseCase,
)
from src.products.application.use_cases.delete_product import (
    DeleteProductCommand,
    DeleteProductUseCase,
)
from src.products.application.use_cases.get_product import (
    GetProductQuery,
    GetProductUseCase,
)
from src.products.application.use_cases.list_products import (
    ListProductsQuery,
    ListProductsUseCase,
)
from src.products.application.use_cases.update_product import (
    UpdateProductCommand,
    UpdateProductUseCase,
)
from src.products.domain.exceptions import ProductNotFoundError


def describe_list_products_use_case():
    def it_returns_products_from_repository(mocker):
        # Arrange
        repository = mocker.Mock()
        expected = [
            ProductDTO(
                id=1,
                name="Phone X",
                price=Decimal("999.99"),
                stock=10,
                category="Electronics",
                description="Flagship phone",
                is_active=True,
                created_at=datetime.utcnow(),
                updated_at=None,
                currency="USD",
            )
        ]
        repository.list.return_value = expected
        use_case = ListProductsUseCase(repository)
        query = ListProductsQuery(
            category="Electronics",
            min_price=Decimal("500"),
            max_price=Decimal("1500"),
            search="phone",
            limit=5,
            offset=0,
        )

        # Act
        result = use_case.execute(query)

        # Assert
        assert result == expected
        repository.list.assert_called_once_with(
            category="Electronics",
            min_price=Decimal("500"),
            max_price=Decimal("1500"),
            search="phone",
            limit=5,
            offset=0,
        )


def describe_get_product_use_case():
    def it_returns_product_when_found(mocker):
        # Arrange
        repository = mocker.Mock()
        dto = ProductDTO(
            id=1,
            name="Laptop",
            price=Decimal("1200.00"),
            stock=5,
            category="Electronics",
            description="Gaming laptop",
            is_active=True,
            created_at=datetime.utcnow(),
            updated_at=None,
            currency="USD",
        )
        repository.get_by_id.return_value = dto
        use_case = GetProductUseCase(repository)

        # Act
        result = use_case.execute(GetProductQuery(product_id=1))

        # Assert
        assert result is dto
        repository.get_by_id.assert_called_once_with(1)

    def it_raises_error_when_product_not_found(mocker):
        # Arrange
        repository = mocker.Mock()
        repository.get_by_id.side_effect = ProductNotFoundError("not found")
        use_case = GetProductUseCase(repository)

        # Act / Assert
        with pytest.raises(ProductNotFoundError):
            use_case.execute(GetProductQuery(product_id=99))


def describe_create_product_use_case():
    def it_persists_product_via_repository(mocker):
        # Arrange
        repository = mocker.Mock()
        persisted = ProductDTO(
            id=7,
            name="Smart Watch",
            price=Decimal("250.00"),
            stock=15,
            category="Electronics",
            description="Wearable device",
            is_active=True,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
            currency="USD",
        )
        repository.create.return_value = persisted
        use_case = CreateProductUseCase(repository)
        command = CreateProductCommand(
            name="Smart Watch",
            price=Decimal("250.00"),
            stock=15,
            category="Electronics",
            description="Wearable device",
            currency="USD",
        )

        # Act
        result = use_case.execute(command)

        # Assert
        assert result is persisted
        repository.create.assert_called_once()
        passed_dto: ProductCreateDTO = repository.create.call_args.args[0]
        assert isinstance(passed_dto, ProductCreateDTO)
        assert passed_dto.name == command.name
        assert passed_dto.price == command.price
        assert passed_dto.stock == command.stock
        assert passed_dto.category == command.category
        assert passed_dto.description == command.description
        assert passed_dto.currency == command.currency


def describe_update_product_use_case():
    def it_updates_existing_product(mocker):
        # Arrange
        repository = mocker.Mock()
        updated = ProductDTO(
            id=3,
            name="Camera",
            price=Decimal("550.00"),
            stock=8,
            category="Electronics",
            description="4K camera",
            is_active=False,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
            currency="USD",
        )
        repository.update.return_value = updated
        use_case = UpdateProductUseCase(repository)
        command = UpdateProductCommand(
            product_id=3,
            name="Camera",
            price=Decimal("550.00"),
            stock=8,
            category="Electronics",
            description="4K camera",
            is_active=False,
            currency="USD",
        )

        # Act
        result = use_case.execute(command)

        # Assert
        assert result is updated
        repository.update.assert_called_once()
        passed_dto: ProductUpdateDTO = repository.update.call_args.args[0]
        assert isinstance(passed_dto, ProductUpdateDTO)
        assert passed_dto.product_id == command.product_id
        assert passed_dto.name == command.name
        assert passed_dto.price == command.price
        assert passed_dto.stock == command.stock
        assert passed_dto.category == command.category
        assert passed_dto.description == command.description
        assert passed_dto.is_active == command.is_active
        assert passed_dto.currency == command.currency


def describe_delete_product_use_case():
    def it_deletes_product_by_id(mocker):
        # Arrange
        repository = mocker.Mock()
        use_case = DeleteProductUseCase(repository)
        command = DeleteProductCommand(product_id=4)

        # Act
        use_case.execute(command)

        # Assert
        repository.delete.assert_called_once_with(4)


