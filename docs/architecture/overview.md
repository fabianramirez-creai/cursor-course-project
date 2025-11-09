# Visión General de Arquitectura

## Componentes principales

- **Frontend (React + Vite)**
  - Arquitectura feature-sliced (`src/features/*`).
  - Consume API vía `shared/services/apiClient`.
  - Build estático servido por Nginx (Docker multi-stage).

- **Backend (FastAPI + Clean Architecture)**
  - Capas:
    - `domain`: entidades ricas (`Product`, `User`), value objects (`Price`), reglas de negocio.
    - `application`: use cases (`ListProducts`, `CreateProduct`, etc.), DTOs, puertos (repositories).
    - `infrastructure`: repositorios SQLite/PostgreSQL, configuraciones, dependencia JWT.
    - `presentation`: routers FastAPI (capa HTTP).
  - Servicios compartidos: `jwt_service`, `shared/database`.

- **Infraestructura**
  - Docker multi-stage para backend y frontend.
  - `docker-compose` para entorno local con PostgreSQL, Redis, Nginx reverse proxy.
  - Terraform (AWS): VPC, ECS Fargate, ALB, RDS, auto-scaling.
  - GitHub Actions para CI/CD (tests, seguridad, build, deploy).

## Flujo de petición
1. Cliente → Nginx (HTTPS) → ALB (AWS).
2. ALB balancea tráfico a tareas ECS (FastAPI).
3. FastAPI ejecuta caso de uso correspondiente (application layer).
4. Los use cases invocan repositorios (infrastructure) que interactúan con RDS Postgres.
5. Respuesta se propaga de vuelta al cliente.

## Integraciones
- **Autenticación**: JWT gestionado en backend, consumo en frontend.
- **Persistencia**: RDS Postgres como base principal; SQLite solo para desarrollo/local.
- **Cache/Mensajería**: Redis reservado para sessions/caching (pendiente).
- **Observabilidad**: CloudWatch Logs; plan futuro para métricas y tracing.

## Principios clave
- Dependencias siempre apuntan hacia el dominio.
- Arquitectura hexagonal/clean: infraestructura reemplazable.
- Código y configuración versionados en monorepo.
- Seguridad y testing integrados en pipelines.
