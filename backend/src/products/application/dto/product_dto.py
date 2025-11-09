from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from typing import Optional

from src.products.domain.entities.product import Product
from src.products.domain.value_objects.price import Price


@dataclass
class ProductDTO:
    id: Optional[int]
    name: str
    price: Decimal
    stock: int
    category: str
    description: Optional[str]
    is_active: bool
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    currency: str = "USD"

    @classmethod
    def from_entity(cls, product: Product) -> "ProductDTO":
        return cls(
            id=product.id,
            name=product.name,
            price=product.price.amount,
            stock=product.stock,
            category=product.category,
            description=product.description,
            is_active=product.is_active,
            created_at=product.created_at,
            updated_at=product.updated_at,
            currency=product.price.currency,
        )

    def to_entity(self) -> Product:
        return Product(
            id=self.id,
            name=self.name,
            price=Price(self.price, self.currency),
            stock=self.stock,
            category=self.category,
            description=self.description,
            is_active=self.is_active,
            created_at=self.created_at,
            updated_at=self.updated_at,
        )


@dataclass
class ProductCreateDTO:
    name: str
    price: Decimal
    stock: int
    category: str
    description: Optional[str] = None
    currency: str = "USD"

    def to_entity(self) -> Product:
        return Product(
            id=None,
            name=self.name,
            price=Price(self.price, self.currency),
            stock=self.stock,
            category=self.category,
            description=self.description,
        )


@dataclass
class ProductUpdateDTO:
    product_id: int
    name: Optional[str] = None
    price: Optional[Decimal] = None
    stock: Optional[int] = None
    category: Optional[str] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None
    currency: str = "USD"


