# Desktop platform acceptance matrix

“Windows and Linux support” is not one test. Record each target actually verified and mark the rest unsupported or unverified.

## Required target matrix

| Target | Checks | Evidence |
|---|---|---|
| Windows 10/11 | Startup, workflow, focus/keyboard, scaling, signing/installer, close/reopen | OS/build version, test output, screenshots, package hash |
| GNOME on Wayland | Startup, workflow, scaling, clipboard, shortcuts, dialogs, shutdown | Compositor/session details, test output, screenshots |
| GNOME on X11 | Same core workflow and lifecycle | Session details, test output, screenshots |
| KDE Plasma on Wayland | Window behavior, theme, focus, dialogs, tray if used | Compositor/session details and result |
| KDE Plasma on X11 | Window behavior and lifecycle | Session details and result |
| XFCE/MATE or other claimed desktops | Window behavior, theme, focus, tray/menu if used | Desktop/version and result |
| Headless CI | Unit/widget tests and any supported software renderer | CI image, libraries, test output |

Do not claim every desktop environment when only a subset is tested. Expand the matrix for each promised target.

## Cross-cutting checks

- 100%, 125%, 150%, and 200% display scaling where supported
- Dark and light themes, long localized text, and font substitution
- Keyboard-only navigation, focus visibility, accessible labels, and screen-reader behavior appropriate to the toolkit
- Start, background work, cancel, close, reopen, forced error, and shutdown
- Network offline/timeout behavior and file-permission failure
- `go test -race ./...` for concurrent lifecycle code
- Production mode has no development remote debugging or unintended listener

## Packaging evidence

- Windows: metadata/icon resources, executable or installer, signing status, and installation/launch test.
- Linux: desktop entry, icon discovery, executable or package, and launch test under each claimed display server.
- Record native library requirements and unsupported package formats rather than promising an AppImage, MSIX, or distro package without testing it.
