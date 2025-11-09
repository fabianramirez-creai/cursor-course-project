# Proyecto E-commerce (Cursor Course)

Plataforma de e-commerce construida como proyecto integral del curso Cursor. Monorepo con backend (FastAPI) y frontend (React), infraestructura como código y pipelines de CI/CD.

## Arquitectura general

- **Frontend**: React 18 + Vite, arquitectura feature-sliced, estilo con Tailwind/CSS Modules. Build estático servido por Nginx.
- **Backend**: FastAPI con Clean Architecture. Capas `domain`, `application`, `infrastructure`, `presentation`. Uso de Value Objects (`Price`), repositorios, casos de uso.
- **Infraestructura**: Docker multi-stage, docker-compose para entorno local, Terraform en AWS (VPC, ECS Fargate, ALB, RDS PostgreSQL). GitHub Actions para CI/CD.

![Arquitectura](docs/architecture/diagrams/README.md)

## Estructura del repositorio

```
backend/      # API FastAPI + casos de uso Clean Architecture
frontend/     # SPA React
docs/         # Documentación técnica
wiki/         # Versión resumida de la documentación
infrastructure/terraform # Infraestructura AWS
.cursor/      # Reglas, notas y ADRs
```

## Requisitos

- Node.js 18 + pnpm (`corepack enable`)
- Python 3.11 + pip
- Docker & Docker Compose
- Terraform >= 1.5 (para IaC)

## Primeros pasos

```
# Backend
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload

# Frontend
cd frontend
corepack enable
pnpm install
pnpm dev
```

Versión Docker:
```
docker compose up --build
```

## Testing

- Backend: `python -m pytest --cov=src`
- Frontend: `pnpm lint`, `pnpm test -- --coverage`
- E2E (API): ver `backend/tests/e2e/test_products_api.py`

Objetivo de cobertura: ≥ 85% backend, ≥ 80% frontend.

## CI/CD

- `backend-ci.yml`: pruebas, seguridad (bandit/safety), build Docker multi-plataforma y despliegue a ECS.
- `frontend-ci.yml`: lint, tests, build, Lighthouse CI, deploy a S3/CloudFront.
- Imágenes publicadas en GHCR (`ghcr.io/<org>/<repo>`).

## Infraestructura

Terraform provee:
- VPC con subnets públicas/privadas, NAT gateways.
- ECS Fargate cluster + auto scaling.
- RDS PostgreSQL cifrado con KMS.
- Application Load Balancer con TLS.

Revisar `infrastructure/terraform/README.md` para variables y comandos.

## Documentación

- Documentación completa en `docs/` (arquitectura, API, desarrollo, troubleshooting).
- Wiki (`wiki/`) para consulta rápida.
- Reglas y decisiones en `.cursor/` (global, dominio, técnico, contextual, ADRs).

## Contribuir

Consulta [CONTRIBUTING.md](CONTRIBUTING.md) antes de abrir PRs.
- Seguir estándares de código y testing.
- Actualizar `CHANGELOG.md`.
- Documentar cambios relevantes.

## Roadmap
- Integrar SQLAlchemy + Alembic.
- Implementar módulo de usuarios y autenticación completa.
- Agregar órdenes, pagos y sus flujos.
- Observabilidad: logs estructurados y métricas.

---

Proyecto educativo mantenido por el equipo de Cursor Labs. Cualquier duda o mejora, abre un issue o contacta al equipo.