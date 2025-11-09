# Diseño de Base de Datos

## Convenciones
- Todas las tablas y columnas usan `snake_case`.
- Claves primarias autoincrementales (`SERIAL/BIGSERIAL`).
- Campos `created_at` y `updated_at` manejados por la base.
- Soft delete mediante `is_active` (boolean) en entidades visibles públicamente.

## Esquema actual (v1)

### Tabla `products`
| Campo          | Tipo        | Descripción                              |
|----------------|-------------|------------------------------------------|
| `id`           | SERIAL PK   | Identificador único                      |
| `name`         | VARCHAR(255)| Nombre comercial                         |
| `price`        | NUMERIC(10,2)| Precio en moneda estándar (USD por defecto) |
| `stock`        | INTEGER     | Cantidad disponible                      |
| `category`     | VARCHAR(80) | Categoría base                           |
| `description`  | TEXT        | Descripción extendida                    |
| `is_active`    | BOOLEAN     | Soft delete / visibilidad                |
| `created_at`   | TIMESTAMP   | Generado por base de datos               |
| `updated_at`   | TIMESTAMP   | Actualizado por triggers/migrations      |

Índices sugeridos:
- `idx_products_category`
- `idx_products_is_active`
- `idx_products_price` (para filtros por rango)

### Tabla `users` (en progreso)
| Campo           | Tipo         | Descripción                            |
|-----------------|--------------|----------------------------------------|
| `id`            | SERIAL PK    | Identificador                          |
| `email`         | VARCHAR(255) | Único, normalizado a minúsculas        |
| `hashed_password` | TEXT      | Hash bcrypt                            |
| `full_name`     | VARCHAR(255) | Opcional                               |
| `is_active`     | BOOLEAN      | Estado del usuario                     |
| `created_at`    | TIMESTAMP    | Generado por base                      |
| `updated_at`    | TIMESTAMP    | Actualizado por triggers/migrations    |

Índices:
- `unique(email)` (aplicado)
- `idx_users_active`

## Tablas futuras
- `orders`, `order_items`, `payments`, `categories`, `inventory_movements`.
- Uso de claves foráneas y restricciones `CHECK` para garantizar integridad.

## Migraciones
- Será gestionado con Alembic (pendiente de integración).
- Estrategia: versiones incrementales con `up`/`down`, seeds mínimos para ambientes.

## Diagrama (Mermaid)
```
erDiagram
    products {
        int id PK
        string name
        decimal price
        int stock
        string category
        string description
        bool is_active
        datetime created_at
        datetime updated_at
    }

    users {
        int id PK
        string email
        string hashed_password
        string full_name
        bool is_active
        datetime created_at
        datetime updated_at
    }
```

Actualiza este documento conforme se agreguen nuevas tablas o constraints.
