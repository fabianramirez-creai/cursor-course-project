class ProductDomainError(Exception):
    """Base class for product domain errors."""


class InvalidProductDataError(ProductDomainError):
    """Raised when product data violates domain rules."""


class ProductNotFoundError(ProductDomainError):
    """Raised when a product cannot be found by the repository."""


