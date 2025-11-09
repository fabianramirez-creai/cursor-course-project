from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Iterable, Optional

from src.products.application.dto.product_dto import ProductDTO
from src.products.application.interfaces.product_repository import ProductRepository


@dataclass(frozen=True)
class ListProductsQuery:
    category: Optional[str] = None
    min_price: Optional[Decimal] = None
    max_price: Optional[Decimal] = None
    search: Optional[str] = None
    limit: int = 20
    offset: int = 0


class ListProductsUseCase:
    """Use case that retrieves products applying optional filters."""

    def __init__(self, repository: ProductRepository) -> None:
        self._repository = repository

    def execute(self, query: ListProductsQuery) -> Iterable[ProductDTO]:
        return self._repository.list(
            category=query.category,
            min_price=query.min_price,
            max_price=query.max_price,
            search=query.search,
            limit=query.limit,
            offset=query.offset,
        )


