# Guía de Debugging

## Backend
- **Logs locales**: ejecutar `uvicorn main:app --reload --log-level debug`.
- **Breakpoints**: usar `pdb` o VSCode debug (configuración `launch.json` pendiente).
- **Pruebas focalizadas**: `pytest tests/unit/products/test_products_use_cases.py -k "list"` para un caso particular.
- **Database**: activar `PRAGMA foreign_keys = ON` y usar `sqlitebrowser` o conectar a Postgres con `psql`.

### Checklist de incidentes
1. Reproducir escenario en staging/dev.
2. Agregar test que falle si no existe.
3. Revisar logs en CloudWatch (filtro `@log, @message`).
4. Verificar métricas ECS (CPU/memoria) y ALB (5xx).
5. Documentar hallazgos en `docs/troubleshooting/common-issues.md`.

## Frontend
- **Herramientas**: React DevTools, Redux/Zustand DevTools (si aplica).
- **Logs**: habilitar sourcemaps (`pnpm dev -- --host`).
- **API**: mockear con MSW (plan) o interceptar con `pnpm test -- --watch`.
- **Performance**: Lighthouse (CI) o Chrome Performance panel.

## Infra
- **Docker**: `docker compose logs -f backend`, `docker ps`.
- **AWS**: `aws ecs describe-services`, `aws logs tail --follow`.
- **Terraform**: `terraform state list` para revisar recursos.

## Herramientas recomendadas
- `httpie` o `curl` para pruebas manuales de API.
- `pgcli` para consultar base de datos.
- `k6` (pendiente) para stress tests.

Mantén esta guía actualizada con tips (atajos VSCode, scripts utilitarios, etc.).
