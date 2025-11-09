from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

from src.products.domain.exceptions import InvalidProductDataError
from src.products.domain.value_objects.price import Price


@dataclass(slots=True)
class Product:
    """
    Domain entity that models a product independently of transport or persistence.
    """

    id: Optional[int]
    name: str
    price: Price
    stock: int
    category: str
    description: Optional[str] = None
    is_active: bool = True
    created_at: Optional[datetime] = field(default=None)
    updated_at: Optional[datetime] = field(default=None)

    def __post_init__(self) -> None:
        self._validate_name()
        self._validate_stock()
        self._validate_category()
        self._sanitize_description()

    def rename(self, new_name: str) -> None:
        if not new_name or not new_name.strip():
            raise InvalidProductDataError("Product name cannot be empty")
        self.name = new_name.strip()
        self.touch()

    def change_price(self, new_price: Price) -> None:
        if not isinstance(new_price, Price):
            raise InvalidProductDataError("Price must be a Price value object")
        self.price = new_price
        self.touch()

    def adjust_stock(self, delta: int) -> None:
        target_stock = self.stock + delta
        if target_stock < 0:
            raise InvalidProductDataError("Stock adjustment results in negative inventory")
        self.stock = target_stock
        self.touch()

    def deactivate(self) -> None:
        self.is_active = False
        self.touch()

    def activate(self) -> None:
        self.is_active = True
        self.touch()

    def touch(self) -> None:
        self.updated_at = datetime.utcnow()

    def _validate_name(self) -> None:
        if not self.name or not self.name.strip():
            raise InvalidProductDataError("Product name is required")
        self.name = self.name.strip()

    def _validate_stock(self) -> None:
        if self.stock < 0:
            raise InvalidProductDataError("Stock cannot be negative")

    def _validate_category(self) -> None:
        if not self.category or not self.category.strip():
            raise InvalidProductDataError("Category is required")
        self.category = self.category.strip()

    def _sanitize_description(self) -> None:
        if self.description is not None:
            description = self.description.strip()
            self.description = description if description else None


