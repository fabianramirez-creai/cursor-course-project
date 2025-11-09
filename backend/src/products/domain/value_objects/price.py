from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP, InvalidOperation


class PriceValidationError(ValueError):
    """Raised when a price value is invalid."""


@dataclass(frozen=True)
class Price:
    """
    Value object that represents a product price.

    Ensures precision, non-negative values and consistent rounding.
    """

    amount: Decimal
    currency: str = "USD"

    def __post_init__(self) -> None:
        try:
            normalized_amount = self._normalize(self.amount)
        except (InvalidOperation, TypeError) as exc:
            raise PriceValidationError("Price amount must be numeric") from exc

        if normalized_amount < Decimal("0.00"):
            raise PriceValidationError("Price amount must be greater than or equal to zero")

        if not self.currency or len(self.currency) != 3:
            raise PriceValidationError("Currency must be a 3-letter ISO code")

        object.__setattr__(self, "amount", normalized_amount)
        object.__setattr__(self, "currency", self.currency.upper())

    @staticmethod
    def _normalize(value: Decimal) -> Decimal:
        """Normalize price to two decimal places using bankers rounding."""
        if not isinstance(value, Decimal):
            value = Decimal(str(value))
        return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    def __add__(self, other: Price | Decimal | float | str) -> Price:
        if isinstance(other, Price):
            self._assert_same_currency(other)
            total = self.amount + other.amount
        else:
            total = self.amount + self._normalize(Decimal(str(other)))
        return Price(total, self.currency)

    def __sub__(self, other: Price | Decimal | float | str) -> Price:
        if isinstance(other, Price):
            self._assert_same_currency(other)
            result = self.amount - other.amount
        else:
            result = self.amount - self._normalize(Decimal(str(other)))
        if result < Decimal("0.00"):
            raise PriceValidationError("Price result cannot be negative")
        return Price(result, self.currency)

    def _assert_same_currency(self, other: Price) -> None:
        if self.currency != other.currency:
            raise PriceValidationError("Price operations require same currency")

    def to_dict(self) -> dict[str, str]:
        return {"amount": str(self.amount), "currency": self.currency}


