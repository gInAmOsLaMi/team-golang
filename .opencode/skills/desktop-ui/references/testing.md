# Desktop UI verification strategy

## Fast tests

- Unit-test view models, validation, formatting, command construction, and state transitions without opening windows.
- Use toolkit-provided windowless/software rendering where available for widget and layout tests.
- Use fake workers/events to test loading, empty, error, cancellation, and completion states deterministically.
- Run `go test ./...`, `go vet ./...`, and `go test -race ./...` for concurrent code.

## Platform integration

- Launch the real application in each claimed desktop/session type.
- Exercise primary workflows with keyboard alone and pointer input.
- Check focus, labels, scaling, long text, dark/light themes, clipboard, dialogs, tray/menu behavior, and reduced animation.
- Start, cancel, close, reopen, and force worker failure. Confirm no orphaned workers or UI process remains.
- Capture screenshots and actual versions. Do not infer one desktop's behavior from another's screenshot.

## Counterfactuals

Break each new behavior and require its focused test to fail:

- Remove the loading/empty/error state.
- Block the UI thread with background work and detect the failed responsiveness check.
- Remove a keyboard action or accessible label.
- Skip worker cancellation and detect the leaked lifecycle.
- Enable production remote debugging and detect the configuration check failure.

Restore the source and rerun the full suite and platform smoke checks. A counterfactual that passes indicates weak evidence and must be explained.
