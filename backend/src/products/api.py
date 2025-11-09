from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field
from starlette.concurrency import run_in_threadpool

from src.products.application.use_cases.create_product import (
    CreateProductCommand,
    CreateProductUseCase,
)
from src.products.application.use_cases.delete_product import (
    DeleteProductCommand,
    DeleteProductUseCase,
)
from src.products.application.use_cases.get_product import (
    GetProductQuery,
    GetProductUseCase,
)
from src.products.application.use_cases.list_products import (
    ListProductsQuery,
    ListProductsUseCase,
)
from src.products.application.use_cases.update_product import (
    UpdateProductCommand,
    UpdateProductUseCase,
)
from src.products.domain.exceptions import InvalidProductDataError, ProductNotFoundError
from src.products.infrastructure.dependencies import (
    get_create_product_uc,
    get_delete_product_uc,
    get_get_product_uc,
    get_list_products_uc,
    get_update_product_uc,
)

router = APIRouter(prefix="/products", tags=["Products"])


class ProductResponse(BaseModel):
    id: int
    name: str
    price: Decimal = Field(..., gt=0)
    currency: str = Field(default="USD", min_length=3, max_length=3)
    stock: int = Field(..., ge=0)
    category: str
    description: Optional[str] = None
    is_active: bool
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    @classmethod
    def from_dto(cls, dto):
        return cls(
            id=dto.id,
            name=dto.name,
            price=dto.price,
            currency=dto.currency,
            stock=dto.stock,
            category=dto.category,
            description=dto.description,
            is_active=dto.is_active,
            created_at=dto.created_at,
            updated_at=dto.updated_at,
        )


class ProductCreateRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    price: Decimal = Field(..., gt=0)
    stock: int = Field(default=0, ge=0)
    category: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = Field(default=None, max_length=1000)
    currency: str = Field(default="USD", min_length=3, max_length=3)


class ProductUpdateRequest(BaseModel):
    name: Optional[str] = Field(default=None, min_length=1, max_length=255)
    price: Optional[Decimal] = Field(default=None, gt=0)
    stock: Optional[int] = Field(default=None, ge=0)
    category: Optional[str] = Field(default=None, min_length=1, max_length=255)
    description: Optional[str] = Field(default=None, max_length=1000)
    is_active: Optional[bool] = None
    currency: Optional[str] = Field(default="USD", min_length=3, max_length=3)


@router.get("/", response_model=List[ProductResponse])
async def list_products(
    category: Optional[str] = Query(None, description="Filter by category"),
    min_price: Optional[Decimal] = Query(None, ge=0, description="Minimum price"),
    max_price: Optional[Decimal] = Query(None, ge=0, description="Maximum price"),
    search: Optional[str] = Query(None, description="Search in product name"),
    limit: int = Query(20, ge=1, le=100, description="Number of products to return"),
    offset: int = Query(0, ge=0, description="Number of products to skip"),
    use_case: ListProductsUseCase = Depends(get_list_products_uc),
):
    query = ListProductsQuery(
        category=category,
        min_price=min_price,
        max_price=max_price,
        search=search,
        limit=limit,
        offset=offset,
    )
    products = await run_in_threadpool(use_case.execute, query)
    return [ProductResponse.from_dto(dto) for dto in products]


@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(
    product_id: int,
    use_case: GetProductUseCase = Depends(get_get_product_uc),
):
    if product_id <= 0:
        raise HTTPException(status_code=400, detail="Invalid product ID")

    try:
        dto = await run_in_threadpool(use_case.execute, GetProductQuery(product_id))
    except ProductNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return ProductResponse.from_dto(dto)


@router.post("/", response_model=ProductResponse, status_code=201)
async def create_product(
    payload: ProductCreateRequest,
    use_case: CreateProductUseCase = Depends(get_create_product_uc),
):
    command = CreateProductCommand(
        name=payload.name,
        price=payload.price,
        stock=payload.stock,
        category=payload.category,
        description=payload.description,
        currency=payload.currency,
    )
    try:
        dto = await run_in_threadpool(use_case.execute, command)
    except InvalidProductDataError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return ProductResponse.from_dto(dto)


@router.put("/{product_id}", response_model=ProductResponse)
async def update_product(
    product_id: int,
    payload: ProductUpdateRequest,
    use_case: UpdateProductUseCase = Depends(get_update_product_uc),
):
    if product_id <= 0:
        raise HTTPException(status_code=400, detail="Invalid product ID")

    command = UpdateProductCommand(
        product_id=product_id,
        name=payload.name,
        price=payload.price,
        stock=payload.stock,
        category=payload.category,
        description=payload.description,
        is_active=payload.is_active,
        currency=payload.currency or "USD",
    )

    try:
        dto = await run_in_threadpool(use_case.execute, command)
    except ProductNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except (InvalidProductDataError, ValueError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return ProductResponse.from_dto(dto)


@router.delete("/{product_id}", status_code=204)
async def delete_product(
    product_id: int,
    use_case: DeleteProductUseCase = Depends(get_delete_product_uc),
):
    if product_id <= 0:
        raise HTTPException(status_code=400, detail="Invalid product ID")

    command = DeleteProductCommand(product_id=product_id)
    try:
        await run_in_threadpool(use_case.execute, command)
    except ProductNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
