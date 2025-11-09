# Diagramas

Se recomienda mantener todos los diagramas en formato **Mermaid** o exportados a SVG/PDF.

## Ejemplo: Diagrama de despliegue
```
graph TD
    Client -->|HTTPS| ALB[Application Load Balancer]
    ALB --> ECS[ECS Fargate Service]
    ECS --> RDS[(Amazon RDS PostgreSQL)]
    ECS --> Redis[(Amazon ElastiCache Redis)]
    ECS --> Logs[CloudWatch Logs]
    ECS -->|Artifacts| S3Media[(S3 Media Bucket)]
    ALB --> Frontend[S3 + CloudFront]
```

## Buenas prácticas
- Nombre de archivos: `YYYY-MM-DD-descripcion.mmd`.
- Incluir README con contexto por diagrama si aplica.
- Si usas herramientas externas (Lucid, Draw.io), exporta a SVG y almacena el archivo fuente en este directorio.
