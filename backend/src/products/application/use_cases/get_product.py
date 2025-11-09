from __future__ import annotations

from dataclasses import dataclass

from src.products.application.dto.product_dto import ProductDTO
from src.products.application.interfaces.product_repository import ProductRepository
from src.products.domain.exceptions import ProductNotFoundError


@dataclass(frozen=True)
class GetProductQuery:
    product_id: int


class GetProductUseCase:
    """Use case to fetch a single product by its identifier."""

    def __init__(self, repository: ProductRepository) -> None:
        self._repository = repository

    def execute(self, query: GetProductQuery) -> ProductDTO:
        product = self._repository.get_by_id(query.product_id)
        if not product:
            raise ProductNotFoundError(f"Product with id={query.product_id} not found")
        return product


