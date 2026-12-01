# Desktop framework choices

Verified from official sources on 2026-12-01. Check current releases and native prerequisites before choosing or installing a toolkit.

## Wails v3

Official site: https://wails.io/

Wails v3.0.0 is the documented stable desktop release for Windows, macOS, and Linux. It combines Go services with a web front end in the operating system's WebView. The documentation describes in-memory IPC without a required localhost server, native menus/tray/dialogs, packaging, and support for common web frameworks.

Choose Wails when the application benefits from shared web UI components, `web-ui-ux`, or existing front-end expertise. The default Linux stack requires GTK 4 and WebKitGTK 6.0; older WebKit2GTK 4.1 systems need a separately verified legacy `-tags gtk3` build. Do not assume identical WebView behavior across operating systems. Test native dependencies, Wayland and X11 behavior, accessibility, focus, scaling, and production remote-debugging settings.

## Fyne

Official site and docs: https://fyne.io/ and https://docs.fyne.io/

Fyne provides a Go-native cross-platform widget toolkit without a web runtime or JavaScript. Its docs cover application lifecycle, goroutines, testing, packaging, accessibility APIs, themes, and Wayland/X11 window contexts.

Choose Fyne for a conventional Go-only desktop application with standard widgets and data binding. Use its documented UI update and testing APIs rather than creating a separate thread model.

## Gio

Official site and Linux requirements: https://gioui.org/ and https://gioui.org/doc/install/linux

Gio provides immediate-mode, cross-platform Go GUIs with a small platform dependency surface. Linux requirements include Wayland, X11, xkbcommon, GLES, and EGL. Build tags can disable X11 or Wayland support.

Choose Gio for custom rendering, animation, or immediate-mode UI that justifies its additional layout, accessibility, and widget work. Do not select it merely for perceived performance; measure the actual application.

## GTK / libadwaita

Choose a GNOME-native toolkit only when GNOME integration and libadwaita presentation are primary requirements. A separate Windows frontend, a larger native dependency chain, or additional portability work may be necessary. Do not describe a GTK-only implementation as universally native across Windows and every Linux desktop.

## Default selection

- **Shared web UI or web-team delivery:** Wails v3.
- **Go-only standard desktop application:** Fyne.
- **Custom immediate-mode graphics:** Gio.
- **GNOME-specific native application:** GTK/libadwaita, with portability costs explicitly accepted.

The default is a starting hypothesis, not a substitute for an architecture decision and a small platform spike.
