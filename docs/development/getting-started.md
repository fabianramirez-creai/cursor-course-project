# Guía de Inicio Rápido

## Prerrequisitos
- Node.js 18 + pnpm (`corepack enable`).
- Python 3.11 + pip.
- Docker + Docker Compose (para entorno completo).
- Make (opcional) o scripts npm/pip equivalentes.

## Clonar repositorio
```bash
git clone git@github.com:<org>/cursor-course-project.git
cd cursor-course-project
```

## Configurar backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env  # crea archivo y ajusta secretos
uvicorn main:app --reload
```

## Configurar frontend
```bash
cd frontend
corepack enable
pnpm install
pnpm dev
```

Aplicación estará accesible en `http://localhost:5173`, API en `http://localhost:8000`.

## Entorno Docker
```bash
docker compose up --build
```
- Servicios: backend, frontend, postgres, redis, nginx reverse proxy.
- Configura variables en `backend/.env` y `docker-compose.yml`.

## Scripts útiles
- Backend:
  - `python -m pytest` → ejecutar tests.
  - `uvicorn main:app --reload` → desarrollo.
- Frontend:
  - `pnpm lint` → ESLint.
  - `pnpm test` → Jest + RTL.
  - `pnpm build` → build producción.

## Documentación
- `docs/` contiene guías por área.
- `wiki/` replicará contenido para Confluence/GitHub Wiki.
