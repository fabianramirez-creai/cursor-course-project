# Optimización de Performance

## Objetivos iniciales
- Tiempo de respuesta API P95 < 300 ms.
- Web Vitals (Lighthouse) ≥ 90 en Performance/Best Practices/Accessibility.
- Uso CPU ECS < 60% promedio, memoria < 70%.

## Backend
- Habilitar connection pooling (pendiente con SQLAlchemy/psycopg).
- Utilizar índices en columnas filtradas frecuentemente (`category`, `price`).
- Cache read-heavy con Redis (por implementar).
- Evitar N+1 queries: centralizar acceso en repositorios.
- Tuneo Uvicorn/Gunicorn: workers calculados `min(2*CPU+1, 8)`.

## Frontend
- Lazy load para páginas pesadas.
- Code splitting con React.lazy + Suspense.
- Imágenes optimizadas (formatos WebP/AVIF).
- Uso moderado de librerías grandes; evaluar bundle analyzer.

## Infraestructura
- Auto Scaling ECS basado en CPU/Requests.
- Activar CloudFront caching para assets estáticos.
- Configurar WAF rate-based rules para mitigar picos.
- Programar backups y vacuum para RDS (mantener estadísticas).

## Observabilidad
- Configurar dashboards CloudWatch (API latency, throughput, errors).
- Alertas: ALB 5xx > 1% por 5 min, RDS CPU > 80%.
- Integrar APM (Datadog, NewRelic o OpenTelemetry) a mediano plazo.

## Roadmap
- Implementar pruebas de carga (`k6`) previo a releases mayores.
- Documentar tuning aplicado y resultados en este archivo.
