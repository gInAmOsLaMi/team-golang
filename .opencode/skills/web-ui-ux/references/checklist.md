# Website UI/UX acceptance checklist

## User workflow

- Primary tasks have a clear entry point, progression, completion, and recovery path.
- Navigation, headings, landmarks, labels, and error messages use clear language.
- Loading, empty, error, success, offline, and permission-denied states are implemented where relevant.
- Existing input is preserved after failed validation and after recoverable partial updates.

## Accessibility

- All actions work with keyboard alone, including menus, dialogs, drag alternatives, and custom controls.
- Focus order follows meaning, focus remains visible, and updates do not unexpectedly move focus.
- Form inputs have programmatic labels, instructions, errors, and appropriate autocomplete/input metadata.
- Text and non-text contrast, zoom/reflow, target size, and reduced motion meet the project's WCAG 2.2 target.
- Dynamic status changes are announced appropriately without flooding assistive technology.
- Automated accessibility findings are reviewed manually; no conformance claim rests only on a scanner.

## Responsive visual design

- Layout is usable at narrow mobile, wide desktop, zoom, long-text, and high-DPI settings.
- Tokens govern color, typography, spacing, focus, themes, and reduced motion.
- Interactive states are visually distinct and do not rely on color alone.
- Images have appropriate alternative text, dimensions, loading behavior, and responsive sources.

## Security and privacy

- Output is escaped for its context; untrusted HTML/script is not injected.
- Mutations require server authorization and suitable CSRF protection for the authentication model.
- Security headers, cookie attributes, TLS behavior, and script/asset sources are deliberate.
- Secrets and personal data are excluded from logs, HTML comments, client storage, and analytics unless explicitly approved.
- Hidden buttons or fields are not treated as an authorization mechanism.

## Verification

- `go test ./...` passes; `go vet ./...` and relevant race/lint checks pass.
- Focused browser tests cover the primary workflow and each new state.
- Keyboard, mobile, dark mode, reduced motion, error response, and failed-network behavior are checked.
- Counterfactuals prove the new tests fail when the behavior is removed or broken; the source is restored and the clean suite passes.
- Actual browser versions, screenshots, accessibility results, and remaining limitations are recorded.
