# Modelo de Seguridad

## Identidad y autenticación
- Usuarios autenticados con email/password.
- Hash de contraseñas mediante bcrypt (`BCRYPT_ROUNDS >= 12`).
- Tokens JWT firmados con secreto por entorno (`JWT_SECRET_KEY`) y expiración por defecto 60 min.
- Plan: refresh tokens persistentes y rotación de claves con KMS.

## Autorización
- Endpoints protegidos exigirán `Authorization: Bearer <token>`.
- Casos de uso consultarán roles/permisos (pendiente de implementación en `users` domain).
- Se espera añadir `scope` en claims para features específicas (p.ej. manejo de inventario).

## Manejo de secretos
- Variables sensibles guardadas en AWS Secrets Manager o Parameter Store.
- GitHub Actions usa Encrypted Secrets + OIDC para desplegar sin almacenar llaves.
- Nunca versionar `.env` ni credenciales en el repositorio.

## Control de acceso a datos
- RDS ejecuta en subred privada sin acceso público.
- Security groups limitan tráfico:
  - ALB expone 80/443.
  - ECS solo acepta tráfico del ALB.
  - RDS solo acepta tráfico del SG de ECS.
- Redis (si se habilita) debe estar en subred privada con SG restringido.

## Comunicaciones
- Frontend → Nginx/ALB usando HTTPS (certificado ACM).
- Servicios internos usan TLS1.2+, security policy `ELBSecurityPolicy-TLS13-1-2-2021-06`.
- HTTP→HTTPS redirigido automáticamente.

## Protección de datos
- RDS con encriptación at-rest (KMS) y en tránsito (TLS).
- Logs de acceso guardados en CloudWatch (pendiente habilitar retención/mascarado).
- Datos sensibles (ej. tokens, contraseñas) nunca guardados en logs.

## Controles adicionales
- Docker images multi-stage, sin root en producción.
- Seguridad de dependencias: `bandit`, `safety` en CI.
- Escaneo de Lighthouse y tests automáticos antes de desplegar.
- Backups automáticos de RDS con retención 7 días; `deletion_protection` activado.

## Checklist pendiente
- Rate limiting (AWS WAF o API Gateway).
- Alertas en CloudWatch para métricas críticas.
- Monitoreo de integridad (GuardDuty, Config) para producción.
