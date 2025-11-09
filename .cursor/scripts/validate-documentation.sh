#!/bin/bash
echo "🔍 Validating documentation coverage..."

# Verificar JSDoc coverage
echo "Checking function documentation..."
npm run docs:coverage | grep "Functions documented" | awk '{print $3}' > /tmp/func_coverage
FUNC_COV=$(cat /tmp/func_coverage | sed 's/%//')
if [ "$FUNC_COV" -lt 95 ]; then
  echo "❌ Function documentation coverage: ${FUNC_COV}% (required: 95%)"
  exit 1
fi

# Verificar API documentation
echo "Checking API documentation..."
python scripts/validate_openapi.py
if [ $? -ne 0 ]; then
  echo "❌ API documentation incomplete"
  exit 1
fi

# Verificar links rotos
echo "Checking for broken links..."
markdown-link-check docs/**/*.md --quiet
if [ $? -ne 0 ]; then
  echo "❌ Broken links found in documentation"
  exit 1
fi

# Validar consistencia de reglas
echo "Validating rules consistency..."
node .cursor/scripts/validate-rules-consistency.js
if [ $? -ne 0 ]; then
  echo "❌ Rules consistency check failed"
  exit 1
fi

echo "✅ All documentation validation checks passed!"