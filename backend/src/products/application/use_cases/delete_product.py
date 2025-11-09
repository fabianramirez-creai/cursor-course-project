from __future__ import annotations

from dataclasses import dataclass

from src.products.application.interfaces.product_repository import ProductRepository


@dataclass(frozen=True)
class DeleteProductCommand:
    product_id: int


class DeleteProductUseCase:
    """Use case that performs a soft delete of a product."""

    def __init__(self, repository: ProductRepository) -> None:
        self._repository = repository

    def execute(self, command: DeleteProductCommand) -> None:
        self._repository.delete(command.product_id)


