# Documentación de API

## Recursos disponibles
- **Productos**
  - `GET /products` – lista productos con filtros (`category`, `price`, `search`, paginación).
  - `POST /products` – crea nuevo producto (requiere JWT).
  - `GET /products/{id}` – obtiene producto específico.
  - `PUT /products/{id}` – actualiza campos (precio, stock, etc.).
  - `DELETE /products/{id}` – soft delete.
- **Usuarios** (en desarrollo)
  - Endpoints de signup/login próximos a implementar.

## Autenticación
- Autenticación Bearer JWT.
- Header obligatorio: `Authorization: Bearer <token>`.
- Tokens generados con `create_token` y verificados con `verify_token`.

## Referencias
- [OpenAPI completo](../docs/api/openapi.yml)
- [Guía de autenticación](../docs/api/authentication.md)
- [Ejemplos de requests/responses](../docs/api/examples/README.md)

Actualiza esta página al agregar nuevos endpoints o flujos.
