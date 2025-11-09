# Reglas de Dominio

Reglas específicas del contexto e-commerce:

1. **Catálogo de Productos**
   - Precio manipulado mediante value object `Price` (decimal 2 decimales).
   - Estado `is_active` determina visibilidad; eliminaciones deben ser soft deletes.
   - Categorías predefinidas se gestionan en la capa de dominio (usar enums/lookup tables).

2. **Inventario**
   - `stock` nunca puede ser negativo; ajustes deben registrarse como eventos (backlog para auditoría).
   - Actualizaciones masivas requieren transacciones y bloqueo optimista (pendiente de implementación ORM).

3. **Autenticación y autorización**
   - Tokens JWT con expiración máxima de 60 minutos, refresh pendiente vía roadmap.
   - Rutas protegidas usan middleware de validación que consulta roles en el dominio usuarios.

4. **Órdenes y pagos (futuro)**
   - Tasa impositiva y descuentos deben aplicarse como value objects.
   - Estados de orden: `pending`, `paid`, `shipped`, `delivered`, `cancelled`.
   - Cancelaciones sólo permitidas antes de `shipped` salvo aprobación manual.

5. **Internacionalización**
   - Texto de UI y correos preparados para i18n (usar claves en vez de strings hardcodeadas).

6. **Auditoría**
   - Entidades críticas (`Product`, `User`, `Order`) deben registrar `created_at` y `updated_at` vía DB y reflejarse en DTOs.

Actualiza este documento cuando se definan nuevas reglas de negocio o se aprueben ADRs relacionados.
