# Reglas Contextuales

Reglas temporales vigentes durante la migración a la nueva arquitectura (Q4 2025):

1. **Migración Clean Architecture**
   - Todos los nuevos módulos backend deben crearse bajo `domain/application/infrastructure`.
   - Código legacy en `src/products/api.py` ya migrado; no volver a usar helpers directos a SQLite.

2. **Testing**
   - Priorizar aumento de cobertura en repositorios y endpoints críticos antes de agregar nuevas features.
   - Todo bugfix debe ir acompañado de test que lo reproduzca.

3. **Documentación**
   - Cada feature mergeada debe actualizar `CHANGELOG.md` y la sección correspondiente en `docs/`.
   - ADRs obligatorios para decisiones que cambien providers, infra o patrones de dominio.

4. **Infraestructura**
   - Terraform es la única fuente de verdad; cambios manuales en AWS requieren registrar hotfix y revertir en IaC.
   - No desplegar a producción sin imagen firmada en GHCR.

Estas reglas se revisarán en la retrospectiva de final de trimestre.
