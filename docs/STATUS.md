# Team Golang status

## Publication

- Repository: https://github.com/gInAmOsLaMi/team-golang
- Author: **Albert L. Delima aka gInAmOs LaMi**
- License: **BSD-2-Clause**
- `ACKNOWLEDGMENTS.md` lists 12 local source checkouts and web-only references. Third-party source trees are not published in the team repository.

## Bundle ready for relocation

Team Golang was created on 2026-12-01 at the path selected by the installer. The top-level `install-team-golang.sh` supports in-place and new-prefix installation. The `team-golang` launcher sets `TEAM_GOLANG_ROOT` to its own directory and starts an isolated OpenCode server so environment substitution uses the bundle root. No user home directory is embedded in the bundle's own files.

## Verified

- Go `1.27.3` and OpenCode `2.4.3` detected.
- 46 skills found in the verified `samber/cc-skills-golang` catalog; its origin is `https://github.com/samber/cc-skills-golang.git`.
- Six bundle skills and their supporting files pass structural validation: `team-golang`, `web-research`, `web-ui-ux`, `desktop-ui`, `google-material-ui`, and `icon-svg-design`.
- Native OpenCode V2 fields and resolved standalone-launcher paths validated.
- The AJAX helper passed JavaScript module syntax checking.
- OpenCode session-skill activation loaded all 52 available skills and returned bodies identical to their local files: 46 Go catalog skills and 6 bundle skills.
- `go_vet`, `go_race`, and `go_test` exited 0 against a temporary Go module. An intentional failure returned exit 1, and the restored clean rerun exited 0.
- MCP initialize/tools-list returned `go-dev-mcp` 1.0.0 and 15 tools.
- EGM source and its installed dependency tree are present.
- Final `make check` passed, including executable checks for the installer, launcher, and tools.
- A separate `--prefix` installation with `--skip-sources --skip-system-deps` passed structural checks, launcher startup, the full dependency report, and `wails3 doctor`.
- No absolute user-home strings remain in the bundle's own files.

## Full dependency installation

The installer installs native dependencies before compiling Go tools. It also reads the complete dependency report without an early pipe close, uses Wails v3's GTK4/WebKitGTK 6.0 stack, and finishes with `wails3 doctor`.

The latest run verified:

- `npm` 9.2.0
- `pkg-config` 1.8.1-4
- Wails CLI 3.0.0
- templ 0.3.1118
- golangci-lint 2.15.0
- govulncheck 1.10.0
- gopls and GCC are present
- GTK 4.18.6 and WebKitGTK 6.0 (2.54.3) are present
- Wayland, X11, xkbcommon, GLESv2, and EGL are present
- `wails3 doctor`: **No issues found — your system is ready for Wails development**

## Source availability

`repo/MANIFEST.md` records the actual commits for `cc-skills-golang`, `opencode-egm`, Wails, Fyne, Gio, templ, htmx, Tailwind CSS, React, Vite, TypeScript, and Material Web. Existing checkouts are preserved. Missing sources are cloned with depth 1, and the Go skill catalog is copied rather than linked so relocation works.

Icon and SVG guidance uses targeted web research. No Material Icons repository checkout is required or restored.

## Additional capabilities verified

- `web-research` saved Material Web, Material Symbols, and SVG 2 sources. `sources.json` uses paths relative to the metadata file so research remains relocatable.
- `google-material-ui` includes the AJAX helper and guidance. `web-ui-ux` and `desktop-ui` cover Go web and desktop applications.
- `icon-svg-design` covers accessible icons, SVG authoring, optimization, and SVG security without a large icon checkout.

## Limits

- Only the Debian `apt` installation path has been executed. `dnf`, `pacman`, `zypper`, and `apk` mappings exist but require testing on their respective distributions.
- Android SDK and signing credentials were not configured; they are optional for desktop development and production signing respectively.
- EGM source and dependencies are structurally validated; an isolated EGM plugin-runtime smoke test was not performed.
- No JavaScript front-end application or native desktop application has been built. Each project still needs its own build, accessibility, and platform test matrix.
- Bundle checks do not imply that an independent Go project passed its tests.
