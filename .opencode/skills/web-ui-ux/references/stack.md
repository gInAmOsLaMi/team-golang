# Website architecture and current references

Verified from official sources on 2026-12-01. Recheck versions and migration guides before installing dependencies.

## Decision table

| Need | Starting point | Why | Main cost |
|---|---|---|---|
| Content site, forms, dashboard, mostly server state | Go `net/http` + templ + CSS; add htmx for partial updates | Server rendering, small client surface, progressive enhancement | Interactive client behavior needs deliberate design |
| Reusable Go HTML components | templ | Components compile to Go and support server/static rendering | Generated code and template-specific tooling |
| Partial page updates without a client framework | htmx 2.x | HTML fragments and request/response model | Focus, history, errors, race handling, and accessibility still need design |
| Utility CSS with project tokens | Tailwind CSS or plain CSS custom properties | Consistent design system and responsive layout | Utility class volume and build tooling; semantics remain the author's responsibility |
| Rich client workflow, offline state, complex editor | React + Vite + TypeScript with a Go API | Established component/tooling ecosystem | Bundle size, client state, hydration/SPA behavior, and API complexity |
| Shared website and desktop web UI | The same front end with Wails v3 | Reuse UI and Go services in native desktop shell | WebView behavior, packaging, accessibility, and platform differences |

Do not adopt every layer at once. A typical small Go application can start with templ, plain CSS tokens, and htmx only where partial updates improve the workflow. A rich application can use React/Vite without also introducing htmx.

## Current evidence

- **templ:** official documentation describes compiled Go HTML components, server-side and static rendering. https://templ.guide/
- **htmx:** official documentation describes HTML-driven AJAX and progressive enhancement; 2.x is the current major line. The documented 2.0.11 example confirms the version to check, not a permanent pin. https://htmx.org/docs/
- **Wails:** official site identifies Wails v3.0.0 as the stable desktop release for Windows, macOS, and Linux, with native OS WebViews, in-memory IPC, and no required localhost port. https://wails.io/
- **WCAG:** W3C WCAG 2.2 is the accessibility reference, including focus visibility/obscuring, target size, redundant entry, and accessible authentication. https://www.w3.org/TR/WCAG22/

## Dependency checks

Before installation:

1. Read the current official installation and migration guides.
2. Check the exact available version with the package manager or `golang-pkg-go-dev` for Go modules.
3. Check licenses, transitive dependencies, and vulnerability evidence relevant to the project.
4. Prefer self-hosted production assets and explicit integrity controls to an unmanaged CDN.
5. Record the selected version and command in the project.

## Testing tools

Use Go handler/render tests for server behavior. Use Playwright or the project's existing browser runner for real workflows, and axe-core or the existing accessibility scanner for automated checks. Add visual regression only where screenshots are deterministic enough to review. These tools supplement, rather than replace, keyboard and assistive-technology evaluation.
