# Team Golang

Team Golang is a reusable OpenCode workspace for Go development. It combines the `cc-skills-golang` catalog, EGM design review and resolution, bounded delegation, and explicit test evidence. Project source stays outside the bundle.

## Requirements

- Linux and Bash
- Go
- Python 3
- OpenCode V2 with `opencode-egm`
- The Go skill catalog at `$TEAM_GOLANG_ROOT/repo/cc-skills-golang/skills`; `make check` links the verified system checkout or clones it when missing

Docker is optional and only used when a project supplies a pinned confirmation environment. The Pony test image is not a Go confirmation environment.

## Check the bundle

```sh
./install-team-golang.sh
# Or install into a new or empty prefix:
./install-team-golang.sh --prefix /path/to/team-golang
```

See `docs/INSTALL.md` for all options. The default installer also installs Go tools into `tools/bin` and native dependencies through the detected package manager (`apt`, `dnf`, `pacman`, `zypper`, or `apk`), with root authorization when required. Use `--skip-system-deps` to leave the host unchanged. Start OpenCode through `./team-golang` so paths resolve relative to the installation. The launcher uses an isolated OpenCode server so the background service does not discard the bundle-root environment variable.

The check validates JSON and Python syntax, required paths, the Go skill catalog, and the local Go toolchain. It does not claim that a Go project passed tests.

Run `make check-ui` for a separate native UI dependency report. It detects missing Go/Node.js/compiler/WebKitGTK/Wayland/X11 requirements without changing packages. See `docs/NATIVE-DEPS.md` before moving to another Linux distribution.

## Use with a project

Put independent projects under `projects/` or start OpenCode in this directory and refer to another project explicitly. The bundle's `opencode.json` registers:

- `golang-how-to` and the rest of the Go skill catalog
- EGM from the local `repo/opencode-egm` checkout and its installed dependency tree
- the local `go-dev` MCP server with filesystem, shell, web, environment, `go_vet`, `go_race`, and `go_test` tools
- the `team-golang` routing skill

Read `PROCESS.md` before a development cycle and `TEAMGOLANG.md` for team assignments. For a new project, choose the architecture and dependency-injection approach before creating files; `golang-project-layout` requires those decisions.

## MCP registration outside this workspace

The bundled config starts `go-dev` automatically for projects covered by this directory tree. To register it globally instead:

```sh
opencode mcp add go-dev --global -- python3 $TEAM_GOLANG_ROOT/tools/go_dev_mcp.py
opencode mcp list
```

Do not register a second server with the same name. See `tools/MCP.md` for the direct protocol check.

## Documents

- `PROCESS.md` — development and verification cycle
- `TEAMGOLANG.md` — team roles and assignment log
- `AGENTS.md` — instructions inherited by projects in this tree
- `docs/SKILLS.md` — Go and EGM skill routing
- `docs/EGM.md` — bounded EGM workflow
- `docs/STATUS.md` — verified bundle status
- `tools/MCP.md` — Go MCP operation and boundaries
- `web-research` — save cited research under `research/`
- `google-material-ui` — Google Material Design 3 and safe AJAX behavior

## UI and AJAX skills

- [`web-ui-ux`](.opencode/skills/web-ui-ux/SKILL.md) covers professional website architecture, design systems, accessibility, security, responsive behavior, and browser verification.
- [`desktop-ui`](.opencode/skills/desktop-ui/SKILL.md) covers Wails, Fyne, Gio, and GTK tradeoffs, Windows and Linux packaging, GNOME/Wayland, X11, KDE, lifecycle, accessibility, and real-platform testing.
- [`google-material-ui`](.opencode/skills/google-material-ui/SKILL.md) covers Material Design 3, with an [AJAX helper](.opencode/skills/google-material-ui/assets/ajax.js) and [AJAX guidance](.opencode/skills/google-material-ui/references/ajax.md).
- [`icon-svg-design`](.opencode/skills/icon-svg-design/SKILL.md) covers accessible icons, custom SVG assets, Material Symbols, optimization, and SVG security.

These are implementation skills, not claims that a generated UI is automatically accessible or compatible with every desktop. Each project must complete its own evidence matrix.

`make check` runs `tools/ensure-ui-sources.sh`, which clones missing Wails, Fyne, Gio, templ, htmx, Tailwind, React, Vite, TypeScript, and Material Web sources into `repo/` and links the verified Go skill catalog when available. Existing checkouts are preserved. These sources support inspection and offline reference; they do not install native libraries or prove application build readiness.

## Acknowledgments

See [ACKNOWLEDGMENTS.md](ACKNOWLEDGMENTS.md) for the upstream projects and their sources.

## Author

**Albert L. Delima aka gInAmOs LaMi** — Project maintainer.

## Boundaries

Temporary artifacts belong in `$TEAM_GOLANG_ROOT/temp`, never `/tmp`. Credentials, project databases, and generated project artifacts do not belong in the bundle. Do not run global MCP registration or change global OpenCode configuration unless the user requests it.
