---
name: Icon and SVG Design
description: Design and review accessible icons and SVG assets, including Material Symbols, custom icon systems, inline SVG, sprites, optimization, and SVG security. Load for icon design, SVG authoring, icon-button behavior, asset cleanup, and visual verification.
compatibility: SVG 2, HTML, CSS, JavaScript, WCAG 2.2, OpenCode V2
---

# Icon and SVG Design

Read `references/svg.md` for local sources and technical checks. Use icons to support a clear interface action or meaning; do not use decoration as a substitute for labels or content.

## Workflow

1. **Define the meaning.** Name the action or information, required sizes, light/dark themes, states, directionality, and whether a visible text label is also required.
2. **Select one icon family.** Keep grid, fill, stroke, corner, and perspective conventions consistent. Material Symbols is the current Google icon set; classic Material Icons is no longer updated. Use `web-research` for targeted official documentation instead of cloning the full icon repository. Download only the assets needed by the independent project and retain their upstream license notices.
3. **Establish the grid.** Use the selected family's canvas, padding, keylines, stroke width, and optical alignment. Check the rendered shape at the actual target sizes rather than relying only on a magnified artboard.
4. **Author portable SVG.** Provide a correct `viewBox`, use simple shapes and paths where practical, and preserve aspect ratio. Use `currentColor` when the icon should inherit text color. Keep IDs unique when inlining multiple assets.
5. **Implement accessibility.** Hide decorative SVG from assistive technology. Give an informative image an accessible name. Put the accessible name on an icon-only button or link and preserve a visible keyboard focus indicator.
6. **Treat SVG as active content.** Do not insert untrusted SVG markup without allowlist sanitization. Reject scripts, event handlers, unexpected external references, and unsafe embedded content. Serve application-owned assets from controlled storage.
7. **Optimize without changing meaning.** Remove editor metadata and unused definitions with a verified optimizer. Preserve `viewBox`, accessibility attributes, required IDs, colors, and geometry. Do not rasterize an icon merely to hide avoidable SVG complexity.
8. **Verify the result.** Parse the SVG and test rendering at target sizes, browser zoom, dark/light themes, high contrast where applicable, right-to-left layouts, and keyboard interaction. Record the source, license, optimizer settings, and visual evidence.

## Non-negotiables

- An icon-only control has an accessible name and a keyboard path.
- A decorative icon does not duplicate adjacent text for assistive technology.
- Color is not the only way an icon communicates a required state.
- Untrusted SVG is sanitized before inline insertion or rendering in a privileged context.
- Optimization does not remove the `viewBox` or alter the intended geometry.
- Every third-party icon retains the attribution and license notices required by its upstream project.
