---
name: Web UI/UX
description: Build professional, accessible, responsive, secure, and performant websites or web applications with Go backends, templ, htmx, modern CSS, or a rich JavaScript front end. Load for website UI/UX architecture, design systems, implementation, review, and browser testing.
compatibility: Go, HTML, CSS, JavaScript, WCAG 2.2, OpenCode V2
---

# Web UI/UX

Build the user's workflow before the visual treatment. A polished interface does not compensate for unclear tasks, missing states, unsafe output, or untested keyboard behavior.

Read `references/stack.md` for architecture choices and `references/checklist.md` for the acceptance gate. Verify current dependency versions and APIs before adding them; the references are evidence, not permanent version pins.

## Workflow

1. **Define the work.** Name the users, tasks, content, data mutations, failure cases, supported browsers, and accessibility target. Keep SEO, offline behavior, authentication, and authorization explicit when relevant.
2. **Choose the smallest suitable architecture.** Use server-rendered HTML with progressive enhancement when it covers the workflow. Use a rich client only for behavior that genuinely needs it. For a new project, settle architecture and dependency injection with the question tool before creating files.
3. **Resolve design and API contracts first.** Run one bounded EGM design review and one resolve. Record routes, components, data shapes, request methods, validation, error responses, and security boundaries before implementation.
4. **Build a design system.** Define color, typography, spacing, sizing, borders, elevation, breakpoints, light/dark themes, focus, and reduced motion as tokens. `assets/tokens.css` is a starting point, not a mandated visual style.
5. **Implement every component state.** Include default, hover, focus-visible, active, disabled, loading, empty, error, and success states where applicable. Preserve focus and user input during updates.
6. **Apply security at the server.** Validate input, authorize mutations, use CSRF protection for cookie-authenticated changes, escape output, restrict script sources, and set deliberate security headers. Hidden controls are not authorization.
7. **Verify at real boundaries.** Test Go handlers and rendering, then browser behavior with keyboard, mobile viewport, zoom, dark mode, reduced motion, network failure, and relevant browsers. Include automated accessibility checks plus human review.
8. **Record evidence.** Keep screenshots, browser tests, accessibility results, performance measurements, and known limitations with the project. Do not claim WCAG conformance from an automated scan alone.

## Non-negotiables

- Use semantic HTML and accessible names before ARIA. Do not add ARIA to compensate for the wrong element.
- Keep keyboard focus visible and unobscured. Provide skip navigation for repeated blocks.
- Meet the project's contrast, target-size, zoom/reflow, and reduced-motion requirements using WCAG 2.2 as the reference.
- Use real text, not placeholder copy, for error and empty states. Explain what happened and what the user can do next.
- Do not insert untrusted HTML with `innerHTML`. Prefer contextual escaping or DOM text APIs.
- Do not require JavaScript for basic reading or form completion unless the product requirement explicitly justifies it.
- Measure performance and responsiveness on the target devices. Do not claim speed from bundle size or framework choice alone.
- Run the Go test suite, race detector where relevant, browser tests, and focused counterfactuals before completion.
