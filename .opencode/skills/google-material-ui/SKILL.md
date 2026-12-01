---
name: Google Material UI
description: Build professional web interfaces using Google Material Design 3 and Material Web Components, with responsive layout, accessibility, safe AJAX, and verified states. Load for Material-themed websites, Wails WebViews, and Material Web Component work.
compatibility: Material Design 3, HTML, CSS, JavaScript, WCAG 2.2
---

# Google Material UI

Use Google Material Design 3 as the design system, not as a substitute for product requirements. Read `references/material-design.md` for current sources and `references/ajax.md` for asynchronous UI behavior.

## Workflow

1. Name the user tasks, navigation model, components, states, supported browsers, and accessibility target before choosing a visual theme.
2. Create a theme from the current Material 3 color, typography, shape, elevation, motion, density, and layout guidance. Use the official Theme Builder when a custom brand theme is needed; do not invent "official" colors.
3. Use Material Web Components when they fit, or implement the same semantics with project components. Read `repo/material-web` before copying component code.
4. Implement navigation, actions, text fields, buttons, dialogs, menus, progress, selection controls, and empty/error states using Material's interaction and accessibility guidance.
5. Support responsive layout, keyboard navigation, visible focus, reduced motion, dark/light themes, long text, zoom, and right-to-left text where required.
6. Add asynchronous behavior through progressive enhancement. Basic reading and form completion should work without JavaScript when practical. Use `assets/ajax.js` only as a starting pattern.
7. Test each state with real content, slow/failing requests, keyboard, mobile, dark mode, zoom, and reduced motion. Run browser and accessibility checks plus counterfactuals.

Material's visual style does not guarantee accessibility or correct behavior. Evaluate the actual result against WCAG 2.2 and the project's acceptance tests.
