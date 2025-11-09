# Arquitectura

## Componentes
- **Frontend**: React 18 + Vite, arquitectura feature-sliced, deploy estático en Nginx/CloudFront.
- **Backend**: FastAPI con Clean Architecture (domain, application, infrastructure, presentation).
- **Infraestructura**: AWS ECS Fargate, RDS PostgreSQL, ALB, Redis (pendiente), Terraform como IaC.

## Flujo de petición
1. Cliente → Nginx/ALB (HTTPS).
2. ALB balancea hacia tareas ECS (FastAPI).
3. Use case resuelve lógica y consulta repositorios.
4. Repositorios usan PostgreSQL (RDS) o caches.
5. Respuesta se retorna al cliente.

## Reglas importantes
- Dependencias solo apuntan hacia adentro (domain no conoce infraestructura).
- Configuración vía variables de entorno (`JWT_SECRET_KEY`, `DATABASE_URL`, etc.).
- Testing estructurado en tres capas: unit, integration, e2e.

Para detalles completos revisar `docs/architecture`.
