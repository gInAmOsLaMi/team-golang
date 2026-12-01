# Material Design 3 references

Use current official Material sources rather than treating this file as a permanent specification.

- Material Design 3: https://m3.material.io/
- Component catalog: https://m3.material.io/components
- Material Web implementation: https://m3.material.io/develop/web
- Material Web source: `repo/material-web` and https://github.com/material-components/material-web
- Accessibility: https://m3.material.io/foundations/accessibility/overview
- WCAG 2.2: https://www.w3.org/TR/WCAG22/

Check the current component API and migration notes before implementation. Material Web is one implementation of Material Design; other component libraries are acceptable when they preserve the same interaction and accessibility requirements.

## Apply the system

- Use the Theme Builder or documented Material 3 roles for color rather than arbitrary brand colors.
- Use the documented type scale, spacing, shape, elevation, and motion as roles and tokens.
- Follow component-specific anatomy and states: enabled, hovered, focused, pressed, dragged, disabled, loading, selected, unselected, error, and indeterminate where applicable.
- Preserve navigation semantics, accessible names, focus order, touch targets, and keyboard behavior.
- Use responsive layout rules and content-driven breakpoints rather than device names alone.
- Verify dark/light themes, long text, localization, right-to-left layout when needed, and reduced motion.
