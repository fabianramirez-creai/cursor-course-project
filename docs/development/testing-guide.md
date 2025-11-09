# Guía de Testing

## Pirámide de pruebas
1. **Unit tests** (base)
   - Backend: pytest (`tests/unit`) cubriendo use cases, value objects, servicios.
   - Frontend: Jest + React Testing Library (`*.test.tsx`) por componente/hook.
2. **Integration tests**
   - Backend: repositorios (SQLite/Postgres), endpoints con `async_client`.
   - Frontend: pruebas de integración futuras con Cypress/Playwright (pendiente).
3. **E2E**
   - API E2E (actualmente `tests/e2e/test_products_api.py`).
   - Frontend + backend end-to-end planificado con Playwright.

## Cobertura objetivo
- Backend: ≥ 85% (requisito CI).
- Frontend: ≥ 80%.
- Utilizar `pytest --cov=src` y `pnpm test -- --coverage`.

## Comandos principales
```bash
# Backend
cd backend
python -m pytest --cov=src --cov-report=term-missing

# Frontend
cd frontend
pnpm test -- --coverage
pnpm lint
```

## Fixtures y utilidades
- `backend/tests/conftest.py` contiene:
  - `sqlite_connection_factory`
  - `product_repository`
  - `test_app` y `async_client`
- Utilizar `pytest-mock` para mocks (`mocker` fixture).
- Datos semilla: usar factories simplificadas (pendiente de crear en `tests/factories`).

## Buenas prácticas
- AAA (Arrange, Act, Assert) y `describe/it` en tests backend.
- Nombrar tests describiendo comportamiento: `it_returns_products_when_repository_ok`.
- Evitar depender de orden; limpiar datos en fixtures.
- Para bugfixes, crear test que reproduzca el bug antes de solucionarlo.

## Automatización
- Workflows GitHub Actions ejecutan:
  - Backend: pytest + coverage, bandit, safety.
  - Frontend: ESLint, Jest, build, Lighthouse.
- Mínimo un revisor debe validar resultados antes de merge.
