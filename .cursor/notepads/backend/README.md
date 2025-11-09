# Notas de Backend

- **Pipelines de datos**: usar repositorios (`ProductRepository`, `UserRepository`) como única puerta a la base de datos.
- **Configuración**: `src/shared/config.py` debe migrarse a `BaseSettings`; anotar progreso en `docs/development/deployment.md`.
- **Autenticación**: `JWTService` en `src/shared/security/jwt_service.py`; cualquier service que requiera tokens debe consumir `get_jwt_service()`.
- **Migrations**: pendiente integrar Alembic; mantener script temporal `init_products_schema`.
- **Observabilidad**: Logging estructurado por implementar (plan usar `structlog`).
- **Tareas**: background jobs se ejecutarán en AWS Lambda (no implementado); evitar lógica pesada en endpoints.
