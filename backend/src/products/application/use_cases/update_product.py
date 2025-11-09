from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Optional

from src.products.application.dto.product_dto import ProductDTO, ProductUpdateDTO
from src.products.application.interfaces.product_repository import ProductRepository


@dataclass(frozen=True)
class UpdateProductCommand:
    product_id: int
    name: Optional[str] = None
    price: Optional[Decimal] = None
    stock: Optional[int] = None
    category: Optional[str] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None
    currency: str = "USD"


class UpdateProductUseCase:
    """Use case to update an existing product."""

    def __init__(self, repository: ProductRepository) -> None:
        self._repository = repository

    def execute(self, command: UpdateProductCommand) -> ProductDTO:
        dto = ProductUpdateDTO(
            product_id=command.product_id,
            name=command.name,
            price=command.price,
            stock=command.stock,
            category=command.category,
            description=command.description,
            is_active=command.is_active,
            currency=command.currency,
        )
        return self._repository.update(dto)


