# Autenticación

La API utiliza **JSON Web Tokens (JWT)** firmados para autenticar y autorizar solicitudes. El servicio central se encuentra en `src/shared/security/jwt_service.py` y expone las funciones `create_token`, `verify_token`, `hash_password`, `verify_password`.

## Flujo de login
1. El usuario envía credenciales (email + password) al endpoint `/auth/login` (pendiente de implementación).
2. El backend valida las credenciales contra la base de datos usando el hash bcrypt.
3. Si son válidas, se genera un token JWT con:
   - `sub`: identificador de usuario.
   - `exp`: fecha de expiración (`ACCESS_TOKEN_EXPIRE_MINUTES`, default 60).
   - `iat`: marca temporal de emisión.
   - Claims adicionales según perfil (roles, scopes).
4. El token se retorna en el cuerpo (y opcionalmente en `Authorization` header) como `Bearer <token>`.

## Uso del token
- Cada petición protegida debe incluir el header:

```
Authorization: Bearer <token>
```

- FastAPI valida el token mediante `get_jwt_service().verify_token()`. Si expira o es inválido, responde 401.

## Hash de contraseñas
- Las contraseñas se almacenan hashing con `bcrypt` y rondas configurables (`BCRYPT_ROUNDS`, mínimo 12).
- Para crear usuarios, usar `hash_password(plain_password)` antes de guardar.
- Verificación con `verify_password(plain_password, hashed_password)`.

## Renovación y expiración
- Actualmente no existe refresh token; cuando expira se debe volver a loguear.
- Recomendado implementar:
  - Refresh tokens persistentes en tabla `user_tokens`.
  - Revalidación automática en frontend antes de expiración (`ACCESS_TOKEN_EXPIRE_MINUTES`).

## Roles y permisos (plan futuro)
- Guardar roles en tabla `user_roles`.
- Incluir `roles` en los claims para enforcement en FastAPI (dependencias).
- Documentar endpoints por rol en esta sección una vez implementado.

## Buenas prácticas
- Rotar `JWT_SECRET_KEY` cada 90 días.
- Mantener secretos en AWS Secrets Manager o Variables protegidas.
- Auditar intentos fallidos y bloquear IP tras múltiples fallos (pendiente).
