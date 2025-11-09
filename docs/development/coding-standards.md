# Estándares de Código

## General
- Seguir reglas globales definidas en `.cursor/rules/global`.
- Utilizar `prettier` (frontend) y `black`/`ruff` (backend, pendiente).
- Commits con formato Conventional Commits.

## Frontend
- Estilo: ESLint + Prettier (ejecutar `pnpm lint` y `pnpm format`).
- Componentes:
  - Un componente por archivo.
  - `Props` definidos con `type` o `interface`.
  - Hooks personalizados en `hooks/` con prefijo `use`.
  - Evitar `any`; usar generics o tipos compartidos en `shared/types`.
- Tests: React Testing Library (`*.test.tsx`) junto a cada componente.
- Estado:
  - Local: `useState`/`useReducer`.
  - Global: future adoption de Zustand/TanStack Query.
- Estilos: Tailwind o CSS Modules. No estilos inline salvo casos puntuales.

## Backend
- Arquitectura: Clean Architecture. No mezclar capas.
- Typing obligatorio: todas las funciones deben retornar anotaciones explícitas.
- Validación:
  - Pydantic models para requests/responses.
  - Raise `HTTPException` con mensajes claros.
- Logging (pendiente): plan estructurado con `structlog`.
- Tests: pytest con AAA y `describe/it`.

## Infrastructure
- Terraform: `terraform fmt` y `terraform validate` antes de commitear.
- YAML (GitHub Actions, docker-compose): usar 2 espacios.
- Dockerfiles: multi-stage, `alpine` si es viable, usuario no root.

## Documentación
- Mantener `docs/` actualizado con cada feature.
- ADRs nuevos cuando cambien patrones, infra o decisiones críticas.

## Revisión de Código
- Checklist PR:
  - Tests y linters pasan.
  - Cobertura no disminuye sin justificación.
  - Documentación actualizada.
  - Comentarios pendientes (TODO, FIXME) con ticket.
