# Notas UI/UX

- **Design system**: basado en Tailwind + componentes personalizados. Mantener tokens en `src/shared/styles`.
- **Accesibilidad**: contrastes AA mínimo, usar etiquetas ARIA en componentes interactivos, testear con keyboard-only.
- **Layouts**: utilizar `Layout/Header.tsx` como header principal; páginas deben envolver contenido en el Layout compartido.
- **Responsive**: breakpoints móviles primero; prueba en width 320px y 1440px antes de cerrar PRs.
- **Copywriting**: textos en español neutro, sin abreviaturas técnicas.
- **Assets**: íconos SVG en `src/assets`, optimizados (SVGO). Evitar PNG salvo imágenes específicas.
