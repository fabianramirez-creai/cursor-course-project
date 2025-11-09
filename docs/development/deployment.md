# Procedimientos de Despliegue

## Overview
- CI/CD automatizado con GitHub Actions.
- Contenedores publicados en GitHub Container Registry (GHCR).
- Infraestructura administrada con Terraform + AWS ECS Fargate.

## Pipeline backend (`.github/workflows/backend-ci.yml`)
1. **Tests**: pytest con cobertura.
2. **Security**: bandit y safety.
3. **Build & push**: Docker multi-plataforma (`linux/amd64`, `linux/arm64`) → `ghcr.io/<repo>/backend`.
4. **Deploy**: Render task definition y update service en AWS ECS (solo en `main`).

### Requisitos
- Secrets configurados: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION`, `AWS_ECS_CLUSTER`, `AWS_ECS_SERVICE`.
- Archivo `infrastructure/aws/task-definition.json` debe existir con contenedor `backend`.

### Rollback
- Usar `aws ecs update-service --force-new-deployment` con imagen anterior.
- Registrar incidente en `docs/troubleshooting/common-issues.md`.

## Pipeline frontend (`.github/workflows/frontend-ci.yml`)
1. **Quality**: ESLint, Jest, build.
2. **Lighthouse**: audit performance (autorun).
3. **Docker**: build + push imagen `ghcr.io/<repo>/frontend`.
4. **Deploy**: sync `dist/` a S3 y invalidar CloudFront.

### Requisitos
- Secrets: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION`, `AWS_S3_BUCKET`, `AWS_CLOUDFRONT_DISTRIBUTION_ID`, `LHCI_GITHUB_APP_TOKEN`.

### Rollback
- Restaurar versión previa en S3 (`aws s3 cp --recursive s3://bucket/backups/<fecha> frontend/dist`).
- Invalidar CloudFront para propagar cambios.

## Despliegue manual (staging/local)
```bash
# Construir imágenes localmente
docker compose -f docker-compose.yml build

# Subir a staging (ejemplo)
docker tag ecommerce-backend ghcr.io/<repo>/backend:staging
docker push ghcr.io/<repo>/backend:staging
```

## Terraform
- Ubicación: `infrastructure/terraform`.
- Pasos:
  ```bash
  terraform init
  terraform fmt
  terraform validate
  terraform plan -out=tfplan
  terraform apply tfplan
  ```
- Variables críticas en `terraform.tfvars` (no versionar secretos).

## Post-Deploy Checklist
- Verificar health check del ALB (`/health`).
- Revisar CloudWatch Logs.
- Ejecutar smoke tests (collection Postman o script).
- Actualizar `CHANGELOG.md` y `docs/deployment` si hubo cambios al proceso.
