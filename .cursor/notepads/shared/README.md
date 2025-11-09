# Notas Compartidas

- **CI/CD**: Workflows `backend-ci.yml` y `frontend-ci.yml` obligatorios; revisar secretos listados en documentación de DevOps.
- **Environments**: `dev`, `staging`, `prod`. Variables almacenadas en AWS SSM + GitHub Secrets.
- **Infra**: Terraform en `infrastructure/terraform`. Antes de aplicar, ejecutar `terraform fmt`, `validate` y `plan`.
- **Branching**: Flujo trunk-based con feature branches cortos. Solo `main` se despliega; crear `release/*` si se requiere freeze.
- **Documentación**: Actualizar `docs/` con cada entrega. Las ADRs viven en `.cursor/memories/architectural-decisions/`.
- **Soporte**: Incidentes P1 requieren notificar en Slack `#ops` y documentar en `docs/troubleshooting/common-issues.md`.
