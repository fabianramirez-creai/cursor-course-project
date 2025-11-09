# Problemas Comunes

## Backend no inicia (error puerto ocupado)
- **Síntoma**: `OSError: [Errno 48] Address already in use`.
- **Solución**: detener procesos previos `lsof -i :8000`, liberar puerto o cambiar `PORT` en `.env`.

## Error JWT “Token verification failed”
- **Causa**: `JWT_SECRET_KEY` incorrecta o caducidad.
- **Solución**: verificar variable de entorno, regenerar secreto, reiniciar servicio.

## `sqlite3.OperationalError: database is locked`
- **Contexto**: desarrollo local SQLite con múltiples procesos.
- **Solución**: usar `reset_database()` o reiniciar app; preferir PostgreSQL en docker-compose.

## `ModuleNotFoundError` en tests
- **Causa**: no activar venv o `PYTHONPATH`.
- **Solución**: `source .venv/bin/activate` y export `PYTHONPATH=src`.

## Frontend: error CORS
- **Síntoma**: `CORS header ‘Access-Control-Allow-Origin’ missing`.
- **Solución**: actualizar `backend/main.py` con dominios correctos o usar proxy de vite (`vite.config.ts`).

## Build frontend falla en CI (`pnpm build`)
- **Causa común**: variables `VITE_*` no definidas.
- **Solución**: añadir `.env.production` o configurar secretos en CI.

## Terraform `Error acquiring the state lock`
- **Solución**: `terraform force-unlock <LOCK_ID>` después de validar que ningún plan esté corriendo.

Documenta nuevos problemas aquí con pasos de mitigación confirmados.
