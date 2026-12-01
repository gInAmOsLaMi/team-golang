---
name: Desktop UI
description: Build professional Go desktop applications for Windows and Linux, including GNOME/Wayland, X11, KDE, and other desktop environments. Use Wails, Fyne, Gio, or a justified native toolkit with lifecycle, accessibility, packaging, and real-platform testing. Load for desktop UI architecture, implementation, review, and release.
compatibility: Go, Windows, Linux, GNOME, Wayland, X11, OpenCode V2
---

# Desktop UI

Choose the toolkit from the application's workflow, accessibility needs, and release targets. Do not claim support for every desktop from a successful build on one machine.

Read `references/frameworks.md` for Wails, Fyne, Gio, and GTK tradeoffs and `references/platforms.md` for the platform acceptance matrix. Check current toolkit versions, native dependencies, and migration guides before installation.

## Workflow

1. **Define the desktop contract.** Name the windows, primary workflows, background work, tray/menu requirements, file access, offline behavior, update model, accessibility needs, and supported operating systems.
2. **Select the toolkit.** Use Wails when sharing a web UI or web expertise is central. Use Fyne for a Go-only component application. Use Gio for justified custom immediate-mode rendering. Use GTK/libadwaita only when GNOME-native presentation matters more than a single portable UI.
3. **Resolve the design.** Run one bounded EGM review and one resolve. Record window/navigation states, UI-thread ownership, worker cancellation, event payloads, native dependencies, packaging, and focused platform tests.
4. **Build the UX system.** Use consistent typography, spacing, icons, focus, keyboard shortcuts, themes, error/empty/loading states, and scaling. Apply `web-ui-ux` to a Wails front end.
5. **Keep the UI responsive.** Run blocking work outside the UI thread with bounded contexts and result events. Define shutdown so workers finish, resources close, and the UI exits in order. Do not share unsynchronized mutable state with widgets.
6. **Secure the shell.** Disable development remote debugging in production, avoid unnecessary localhost listeners, validate IPC and file paths, restrict remote content, and keep credentials out of front-end code and logs.
7. **Package per platform.** Supply application metadata, icons, desktop entries or Windows resources, and appropriate signing/installers. Do not treat an unsigned development binary as a trusted production release.
8. **Verify on real targets.** Test behavior, accessibility, lifecycle, packaging, and race conditions on each claimed OS/display combination. Record unsupported combinations instead of claiming universal desktop compatibility.

## Non-negotiables

- Every window and action has a keyboard path, visible focus, accessible label, and usable error state.
- HiDPI, text scaling, long text, dark/light themes, and reduced animation are deliberate and tested.
- UI calls happen only through the toolkit's documented UI-thread/event model.
- Startup, close, cancel, reopen, and shutdown-after-error are tested, not assumed.
- Browser and UI tests do not replace real Windows, GNOME/Wayland, and X11 smoke tests when those targets are claimed.
- New behavior has focused tests and counterfactual failures before the clean full suite is accepted.
