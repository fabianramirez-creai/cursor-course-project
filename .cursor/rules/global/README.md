# Reglas Globales

Estas reglas aplican a **todo** el monorepo del e-commerce:

1. **Convenciones de naming**
   - Variables y funciones: `camelCase`
   - Componentes React: `PascalCase`
   - Archivos: `kebab-case`
   - Constantes: `UPPER_SNAKE_CASE`
   - Tablas/columnas SQL: `snake_case`

2. **Organización del código**
   - Un componente React por archivo con su test `*.test.tsx` adyacente.
   - Imports ordenados: dependencias externas → módulos internos → rutas relativas.
   - Evitar `default export`; preferir `export const`.

3. **TypeScript estricto**
   - `strict` habilitado en tsconfig.
   - Prohibido usar `any` sin justificar con comentario `// eslint-disable-next-line @typescript-eslint/no-explicit-any` y seguimiento en backlog.

4. **Documentación y JSDoc**
   - Funciones públicas (hooks, servicios, endpoints) deben incluir JSDoc con descripción, parámetros y retorno.

5. **Testing obligatorio**
   - Cobertura mínima 85% backend, 80% frontend.
  - Nuevas features requieren unit + integration tests según la pirámide definida en `docs/development/testing-guide.md`.

6. **Seguridad**
   - Secretos y llaves solo por variables de entorno o AWS Secrets Manager.
   - Validación de entrada en todos los boundaries (FastAPI routers, React forms).

7. **Commits y PRs**
   - Seguir convención Conventional Commits (`feat:`, `fix:`, etc.).
   - PRs deben referenciar ticket y describir pruebas realizadas.

8. **Infraestructura como código**
   - Cambios en Terraform requieren `terraform plan` adjunto en el PR.
   - No modificar recursos manualmente en AWS sin ADR/documentación posterior.

Mantén este documento actualizado conforme se tomen nuevas decisiones a nivel global.
