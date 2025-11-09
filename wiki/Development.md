# Guía de Desarrollo

## Setup rápido
```bash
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

## Scripts útiles
- Backend: `python -m pytest`, `uvicorn main:app --reload`
- Frontend: `pnpm lint`, `pnpm test`, `pnpm build`
- Docker Compose: `docker compose up --build`

## Estándares
- Naming: camelCase / PascalCase / kebab-case / snake_case según la convención global.
- TypeScript estricto; evitar `any`.
- Documentar funciones públicas con JSDoc.
- Tests obligatorios (unit + integration según corresponda).

## Despliegue
- GitHub Actions ejecuta pipelines para backend y frontend.
- Terraform en `infrastructure/terraform` para IaC.
- Ver `docs/development/deployment.md` para detalles y checklist de release.
