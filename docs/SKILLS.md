# Go and EGM skill routing

## Always start with the router

Load `golang-how-to` for every Go coding, review, debugging, or setup task. It selects the primary and applicable secondary skills. Do not load only a familiar skill when the task crosses boundaries.

## Common routes

| Task | Primary skill | Also apply |
|---|---|---|
| New project structure | `golang-project-layout` | `golang-design-patterns`, `golang-dependency-injection`, `golang-lint` |
| API or architecture | `golang-design-patterns` | `golang-structs-interfaces`, `golang-naming` |
| CLI | `golang-cli` | `golang-spf13-cobra`, `golang-spf13-viper` when used |
| Config precedence | `golang-spf13-viper` | `golang-spf13-cobra` when applicable |
| Errors | `golang-error-handling` | `golang-safety` for nil/overflow/resource risks |
| Goroutines/channels/shared state | `golang-concurrency` | `golang-context` for deadlines and cancellation |
| Tests | `golang-testing` | `golang-stretchr-testify` when used |
| Testify suites/mocks | `golang-stretchr-testify` | `golang-testing` |
| Fuzzing or race diagnosis | `golang-troubleshooting` | `golang-safety`, `golang-concurrency` where relevant |
| Benchmarks/profiles | `golang-benchmark` | `golang-performance` after identifying a bottleneck |
| Optimization | `golang-performance` | `golang-benchmark` for measurement |
| Observability | `golang-observability` | `golang-samber-slog` when using its extensions |
| SQL | `golang-database` | `golang-error-handling`, `golang-security` |
| gRPC | `golang-grpc` | `golang-testing`, `golang-error-handling` |
| GraphQL | `golang-graphql` | `golang-testing`, `golang-error-handling` |
| OpenAPI annotations | `golang-swagger` | framework-specific skills as needed |
| Dependency changes | `golang-dependency-management` | `golang-pkg-go-dev`, `golang-security` for vulnerabilities |
| Package documentation lookup | `golang-pkg-go-dev` | local `gopls` for already-resolved source |
| Local symbols/refactors | `golang-gopls` | `golang-refactoring` for structural changes |
| Security/trust boundaries | `golang-security` | `golang-safety`, `golang-lint` |
| CI | `golang-continuous-integration` | `golang-lint`, `golang-security`, `golang-testing` |
| Documentation | `golang-documentation` | `golang-naming`, `golang-testing` for executable examples |
| Website UI/UX | `web-ui-ux` | `golang-security`, `golang-testing`, `golang-continuous-integration` |
| Desktop UI with Wails | `desktop-ui` + `web-ui-ux` | `golang-concurrency`, `golang-security`, `golang-testing` |
| Desktop UI with Fyne or Gio | `desktop-ui` | `golang-concurrency`, `golang-testing`, `golang-benchmark` for measured rendering issues |
| Google Material Design 3 and AJAX | `google-material-ui` | `web-ui-ux`, `golang-security`, `golang-testing` |
| Icons and SVG assets | `icon-svg-design` | `web-ui-ux`, `golang-security`, `golang-testing` |
| Research and evidence collection | `web-research` | local package sources for Go |
| Modernization | `golang-modernize` | `golang-lint` |

The catalog also contains skills for data structures, DI libraries, Cobra/Viper, and the samber packages. Use their dedicated skill when the project imports the corresponding library.

## EGM route

1. `egm-review` runs the selected bounded design-review flow.
2. `egm-design` supplies adversarial design criticism.
3. `egm-resolve` classifies each finding and records accepted textual fixes.
4. `egm-synthesizer` consolidates multiple reviewer reports when the selected flow requires it.

TheThe orchestrator integrates changes. Reviewer agents stay read-only. Use the question tool for EGM gates and write large artifacts to the project.
