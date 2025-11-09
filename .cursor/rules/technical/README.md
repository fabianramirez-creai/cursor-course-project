# Reglas Técnicas

1. **Arquitectura**
   - Backend adopta Clean Architecture: capas `domain` → `application` → `infrastructure` → `presentation`.
   - Frontend usa arquitectura feature-sliced (`src/features/<Feature>`).
   - Se prohíbe importar directamente infraestructura desde domain/application.

2. **Frameworks y librerías**
   - Backend: FastAPI, SQLAlchemy (aún por integrar), Pydantic v2, pytest.
   - Frontend: React 18, Vite, Zustand (estado local), TanStack Query (futuro).
   - CSS: Tailwind o CSS Modules; no styled-components.

3. **Persistencia**
   - PostgreSQL como origen primario; SQLite solo para desarrollo/tests.
   - Migrations gestionadas con Alembic (pendiente de setup, prioridad alta).

4. **APIs**
   - Todos los endpoints deben exponer esquemas Pydantic para solicitudes/respuestas.
   - Errores personalizados deben usar `HTTPException` con códigos y mensajes claros; sin mensajes genéricos para validaciones.

5. **Seguridad**
   - Hash de contraseñas con bcrypt cost configurable (`BCRYPT_ROUNDS` >= 12).
   - JWT firmado con clave rotada por entorno; renovar cada 90 días.
   - CORS restringido en producción a dominios permitidos.

6. **Observabilidad**
   - Logs estructurados en JSON (pendiente de logging config).
   - CloudWatch Logs y métricas ECS activadas.
   - Configurar tracing (OpenTelemetry) en iteración futura.

7. **CI/CD**
   - Workflows GitHub Actions deben pasar antes de mergear.
   - Docker multi-stage obligatorio; imágenes base Alpine preferidas.

Mantén este listado actualizado conforme se aprueben nuevas decisiones técnicas.
