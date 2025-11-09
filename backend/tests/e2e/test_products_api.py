from __future__ import annotations

from decimal import Decimal

import pytest
from httpx import AsyncClient


def describe_products_endpoints():
    @pytest.mark.asyncio
    async def it_lists_products(async_client: AsyncClient):
        # Act
        response = await async_client.get("/products")

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)

    @pytest.mark.asyncio
    async def it_creates_product(async_client: AsyncClient):
        # Act
        payload = {
            "name": "USB-C Hub",
            "price": "89.99",
            "stock": 10,
            "category": "Electronics",
            "description": "7-in-1 hub",
            "currency": "USD",
        }
        response = await async_client.post("/products", json=payload)

        # Assert
        assert response.status_code == 201, response.text
        data = response.json()
        assert data["name"] == "USB-C Hub"
        assert data["price"] == "89.99"
        assert data["currency"] == "USD"

    @pytest.mark.asyncio
    async def it_updates_product(async_client: AsyncClient):
        # Arrange
        create_payload = {
            "name": "Mechanical Keyboard",
            "price": "120.00",
            "stock": 20,
            "category": "Electronics",
            "description": "RGB keyboard",
            "currency": "USD",
        }
        create_response = await async_client.post("/products", json=create_payload)
        product_id = create_response.json()["id"]

        # Act
        update_payload = {
            "price": "99.99",
            "stock": 15,
            "description": "RGB keyboard with switches",
        }
        response = await async_client.put(f"/products/{product_id}", json=update_payload)

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["price"] == "99.99"
        assert data["stock"] == 15
        assert data["description"] == "RGB keyboard with switches"

    @pytest.mark.asyncio
    async def it_soft_deletes_product(async_client: AsyncClient):
        # Arrange
        create_payload = {
            "name": "Wireless Charger",
            "price": "39.99",
            "stock": 25,
            "category": "Electronics",
            "description": "Fast charging pad",
            "currency": "USD",
        }
        create_response = await async_client.post("/products", json=create_payload)
        product_id = create_response.json()["id"]

        # Act
        delete_response = await async_client.delete(f"/products/{product_id}")
        list_response = await async_client.get("/products")
        products = list_response.json()

        # Assert
        assert delete_response.status_code == 204
        assert all(product["id"] != product_id for product in products)


