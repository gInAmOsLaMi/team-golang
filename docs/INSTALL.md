# Install Team Golang on Linux

The installer supports the current bundle location or a new installation prefix. It does not hardcode a user home directory and does not require Git metadata in the bundle itself.

## Requirements

- Linux and Bash
- `git`, `go`, `python3`, `opencode`, and `tar`
- Node.js/npm when EGM dependencies cannot be reused from an existing OpenCode cache or when building JavaScript front ends
- Go 1.26 or newer for the selected Wails and templ versions
- GTK 4 and WebKitGTK 6.0 for Wails v3's default Linux stack, plus the native UI dependencies described in `docs/NATIVE-DEPS.md` for the applications you build

By default, the installer also installs required Go tools into `tools/bin` and native packages through `apt`, `dnf`, `pacman`, `zypper`, or `apk`. Package installation may request root authorization through `sudo` or `pkexec`. Use `--skip-system-deps` to keep the host unchanged and perform only source/config validation.

## Install in place

```sh
./install-team-golang.sh
```

## Install at another path

The prefix must be new or empty:

```sh
./install-team-golang.sh --prefix /path/to/team-golang
```

The installer copies the bundle, including downloaded source checkouts, and validates the new location. Existing nonempty prefixes are refused rather than overwritten.

## Options

```text
--skip-sources      Validate without cloning missing source repositories
--skip-system-deps  Do not install Go tools or operating-system packages
--register-mcp      Register go-dev globally with the OpenCode CLI
```

Global MCP registration is never done by default.

## Start OpenCode

```sh
./team-golang
```

The launcher sets `TEAM_GOLANG_ROOT` to its own directory. It starts an isolated OpenCode server so environment substitution uses the bundle root instead of the shared server's environment. OpenCode uses that variable for skills, EGM, and the Go MCP paths, so the bundle can be moved between users and distributions.

## Validate

```sh
make check
make check-ui
make protocol-check
wails3 doctor
```

`make check` links or copies the installed Go skill catalog and downloads any missing source repositories. `make check-ui` reports native UI requirements without changing packages. `wails3 doctor` checks the Wails build environment itself; the successful run reported no issues. See `docs/NATIVE-DEPS.md` before expecting desktop applications to run on other targets.
