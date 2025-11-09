from __future__ import annotations

from abc import ABC, abstractmethod
from decimal import Decimal
from typing import Iterable, Optional

from src.products.application.dto.product_dto import (
    ProductCreateDTO,
    ProductDTO,
    ProductUpdateDTO,
)


class ProductRepository(ABC):
    """Repository port defining persistence operations for products."""

    @abstractmethod
    def list(
        self,
        *,
        category: Optional[str] = None,
        min_price: Optional[Decimal] = None,
        max_price: Optional[Decimal] = None,
        search: Optional[str] = None,
        limit: int = 20,
        offset: int = 0,
    ) -> Iterable[ProductDTO]:
        raise NotImplementedError

    @abstractmethod
    def get_by_id(self, product_id: int) -> ProductDTO:
        raise NotImplementedError

    @abstractmethod
    def create(self, product: ProductCreateDTO) -> ProductDTO:
        raise NotImplementedError

    @abstractmethod
    def update(self, update_data: ProductUpdateDTO) -> ProductDTO:
        raise NotImplementedError

    @abstractmethod
    def delete(self, product_id: int) -> None:
        raise NotImplementedError


