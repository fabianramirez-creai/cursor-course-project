# Ejemplos de API

## Listar productos

**Request**
```
GET /products?category=Electronics&limit=10 HTTP/1.1
Host: api.example.com
Authorization: Bearer <token>
```

**Response**
```json
[
  {
    "id": 42,
    "name": "Mechanical Keyboard",
    "price": "129.99",
    "currency": "USD",
    "stock": 20,
    "category": "Electronics",
    "description": "RGB keyboard with hot-swappable switches",
    "is_active": true,
    "created_at": "2025-11-09T16:20:00Z",
    "updated_at": "2025-11-09T16:20:00Z"
  }
]
```

## Crear producto

**Request**
```http
POST /products HTTP/1.1
Host: api.example.com
Authorization: Bearer <token>
Content-Type: application/json

{
  "name": "USB-C Hub",
  "price": 89.99,
  "currency": "USD",
  "stock": 10,
  "category": "Electronics",
  "description": "7-in-1 hub"
}
```

**Response**
```json
{
  "id": 51,
  "name": "USB-C Hub",
  "price": "89.99",
  "currency": "USD",
  "stock": 10,
  "category": "Electronics",
  "description": "7-in-1 hub",
  "is_active": true,
  "created_at": "2025-11-09T17:00:00Z",
  "updated_at": "2025-11-09T17:00:00Z"
}
```

## Manejo de errores

**Response 404**
```json
{
  "detail": "Product not found"
}
```

**Response 400**
```json
{
  "detail": "Price must be greater than 0"
}
```

Agrega nuevos ejemplos para endpoints futuros (usuarios, órdenes, autenticación) conforme se implementen.
