from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from src.products.application.dto.product_dto import ProductCreateDTO, ProductDTO
from src.products.application.interfaces.product_repository import ProductRepository


@dataclass(frozen=True)
class CreateProductCommand:
    name: str
    price: Decimal
    stock: int
    category: str
    description: str | None = None
    currency: str = "USD"


class CreateProductUseCase:
    """Use case to create a new product in the catalog."""

    def __init__(self, repository: ProductRepository) -> None:
        self._repository = repository

    def execute(self, command: CreateProductCommand) -> ProductDTO:
        dto = ProductCreateDTO(
            name=command.name,
            price=command.price,
            stock=command.stock,
            category=command.category,
            description=command.description,
            currency=command.currency,
        )
        return self._repository.create(dto)


