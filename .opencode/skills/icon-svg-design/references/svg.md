# Icon and SVG references

## Targeted Material Symbols research

Use `web-research` for focused searches of the official Material Symbols documentation and icon browser. Save citations under `research/` and download only the specific assets required by the independent project. The full `google/material-design-icons` checkout is not required for routine icon or SVG work.

The upstream README distinguishes Material Symbols from classic Material Icons. Material Symbols is the current set; classic Material Icons is no longer updated. Review the current upstream license before selecting or modifying an asset.

- Upstream source and license information: https://github.com/google/material-design-icons
- Icon browser: https://fonts.google.com/icons
- Material Symbols guide: https://developers.google.com/fonts/docs/material_symbols/
- Saved research: `research/2026-12-02-material-symbols-and-material-icons.md`

The upstream icons use Apache License 2.0. Retain notices required by the selected assets.

## SVG language reference

W3C SVG 2 defines SVG document structure, coordinate systems, `viewBox`, paths, shapes, painting, linking, scripting, and accessibility considerations. Check browser support for the features used by an asset instead of assuming every SVG 2 feature is available.

- Specification: https://www.w3.org/TR/SVG2/
- Accessibility appendix: https://www.w3.org/TR/SVG2/access.html
- Saved research: `research/2026-12-02-svg-2-specification.md`

## Authoring checks

- Use `viewBox` for scalable geometry and deliberate `width`/`height` or CSS sizing.
- Use `currentColor` for monochrome icons that follow surrounding text color.
- Keep fills, strokes, line caps, and line joins consistent with the selected icon family.
- Prefix IDs used by gradients, masks, clips, and reusable symbols when inline assets could share a document.
- Preserve a sensible `preserveAspectRatio` behavior and inspect clipped or distorted edges.
- Convert text to paths only when the asset is purely graphical and the loss of selectable/searchable text is intentional.

## Accessibility checks

- Decorative inline SVG: use `aria-hidden="true"` and keep it outside the accessibility name of adjacent text.
- Informative standalone SVG: provide an appropriate image role and accessible name.
- Icon-only button or link: name the control itself; an SVG title alone is not a substitute for the control's accessible name.
- Test focus, target size, contrast, forced-colors behavior where supported, zoom, and reduced motion for animated assets.

## Security and optimization checks

SVG can contain scripts, event handlers, links, external resources, and embedded foreign content. Sanitize untrusted SVG with an allowlist appropriate to the rendering context. Do not rely on file-extension checks or a visual preview as sanitization.

Remove unnecessary metadata and unused definitions with a pinned, reviewed optimizer configuration. Compare the optimized asset visually and structurally with the original. Keep source files when optimization is lossy or when later editing is expected.
