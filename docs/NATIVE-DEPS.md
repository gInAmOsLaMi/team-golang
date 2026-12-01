# Native UI dependencies on Linux

The repositories in `repo/` are source references. They do not supply the complete native development environment for every Linux distribution.

## Install and detect dependencies

Run `./install-team-golang.sh` to install Go tools into `tools/bin` and native packages through `apt`, `dnf`, `pacman`, `zypper`, or `apk`. Package installation may request root authorization. Use `--skip-system-deps` to leave the host unchanged.

Run the read-only report afterward:

```sh
cd $TEAM_GOLANG_ROOT
make check-ui
```

The report covers Go, Node.js, npm, Wails and templ CLIs, a C compiler, `pkg-config`, GTK 4, WebKitGTK 6.0, Wayland, X11, xkbcommon, GLES, and EGL. It changes no packages and does not prove that an application works.

For Wails v3's default GTK4 stack on Debian 13 or Ubuntu 24.04+, the official package example is `build-essential pkg-config libgtk-4-dev libwebkitgtk-6.0-dev`. Older distributions that ship only WebKit2GTK 4.1 need the separate legacy `-tags gtk3` build path; the installer does not claim that legacy path is verified.

## Install from current upstream instructions

Use the target distribution's package manager and the current official guides:

- Wails installation: https://wails.io/quick-start/installation/
- Fyne getting started: https://docs.fyne.io/started/
- Gio Linux dependencies: https://gioui.org/doc/install/linux

Gio's guide lists Fedora and Ubuntu packages for Wayland, X11, xkbcommon, GLES, EGL, libXcursor, and optional Vulkan support. Package names and available versions differ between distributions and releases. Do not substitute a package list from another distro without checking it.

## Portability boundary

A source checkout can be copied to another Linux machine, but readiness still depends on:

- Go and module build dependencies
- Node.js/npm for JavaScript front-end builds
- WebKitGTK for Wails
- Wayland/X11 and graphics development libraries for native toolkits
- Target desktop sessions for integration tests
- Platform-specific signing and packaging tools

Run `make check` after copying the bundle to link or download sources, then run `make check-ui` and the project's own tests. Record missing requirements instead of claiming universal Linux compatibility.
