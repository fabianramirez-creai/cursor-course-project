# Resolución de Problemas

## Problemas frecuentes
- Backend no inicia (puerto ocupado) → liberar puerto o cambiar `PORT`.
- Error JWT “Token verification failed” → revisar `JWT_SECRET_KEY`/expiración.
- `sqlite3.OperationalError: database is locked` → reiniciar app o usar Postgres.
- CORS bloqueado en frontend → ajustar configuración CORS en FastAPI o proxy de Vite.

Consulta `docs/troubleshooting/common-issues.md` para lista detallada.

## Debugging
- Guía paso a paso en `docs/troubleshooting/debugging-guide.md`.
- Revisar logs: `docker compose logs`, CloudWatch (producción).
- Reproducir con `pytest -k` o scripts específicos.

## Performance
- Estrategias en `docs/troubleshooting/performance-tuning.md`.
- Monitorear métricas (ALB 5xx, CPU ECS, Web Vitals).

Actualiza esta página y los documentos relacionados cuando documentes un nuevo incidente.
