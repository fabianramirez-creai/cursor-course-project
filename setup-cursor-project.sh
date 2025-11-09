#!/bin/bash
echo "🚀 Configurando estructura de proyecto Cursor AI..."

# Crear estructura de directorios
mkdir -p .cursor/{rules/{patterns},notepads/{ui-ux,backend,shared},memories/{architectural-decisions,technology-choices,lessons-learned},config}

# Crear archivos base
touch .cursor/rules/{global.mdc,frontend.mdc,backend.mdc,testing.mdc}
touch .cursor/rules/patterns/{react-components.mdc,api-design.mdc,database-patterns.mdc}
touch .cursor/notepads/ui-ux/{design-system.md,accessibility.md,component-library.md}
touch .cursor/notepads/backend/{api-standards.md,database-conventions.md,security-guidelines.md}
touch .cursor/notepads/shared/{coding-standards.md,git-workflow.md,deployment-guide.md}
touch .cursor/config/{models.json,context-settings.json,workspace.json}

echo "✅ Estructura creada exitosamente"
echo "📝 Próximo paso: Configurar Rules y Notepads según tu proyecto"