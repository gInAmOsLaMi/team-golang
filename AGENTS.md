# Team Golang — Agent Instructions

## Required Go skills

- Load `golang-how-to` at the start of every Go coding, review, debugging, or setup task. Load its primary and applicable secondary skills together.
- Load `team-golang` for work that uses this bundle's development process.
- Use EGM for one bounded design review and one resolve before implementation. Do not turn a component review into an open-ended review loop.
- Load `web-ui-ux` for website UI/UX work and `desktop-ui` for Go desktop UI work, including Wails, Fyne, Gio, Windows, GNOME/Wayland, and X11.
- Load `google-material-ui` for Google Material Design 3 and safe AJAX behavior. Load `icon-svg-design` for icons and SVG assets. Load `web-research` for research tasks and save cited results under `research/`.

## Scope

Project source belongs in an independent project, not in the team bundle. Read the project's own instructions, `go.mod`, roadmap, and current verification status before selecting work. Right-size architecture and dependency injection to the project instead of copying another project's structure.

## Commands

- Format: `gofmt -s -w .`
- Full tests: `go test ./...`
- Focused test: `go test ./path/to/package -run '^TestName$' -count=1`
- Race tests: `go test -race ./...`
- Vet: `go vet ./...`
- Lint when configured: `golangci-lint run ./...`
- Integration tests when separated by tags: `go test -tags=integration ./...`
- Dependency vulnerability check when relevant: `govulncheck ./...`
- Bundle validation: `make check`

Use the project's Makefile and documented commands when they differ. Do not run Git commands unless the project allows them and the user requests the operation.

## Team conventions

- At most two coding subagents run concurrently, with disjoint file ownership.
- New subagents use only `subagent1`–`subagent4`; never use primary model. Web search is allowed when local evidence is insufficient.
- Record assignments and outcomes in the project's `.opencode/agent-log.md` and `TEAMGOLANG.md`.
- Store temporary probes, logs, backups, and scratch files under `$TEAM_GOLANG_ROOT/temp`, never `/tmp`.
- Run `tools/ensure-ui-sources.sh` when UI reference sources are missing. It preserves existing checkouts and does not install native system dependencies or project packages. Run `install-team-golang.sh` to install the Go tools and native dependencies, or `--skip-system-deps` to leave the host unchanged.
- Preserve credentials and secret files outside prompts, logs, source, and generated artifacts.
- Treat each counterfactual failure as required evidence for new behavior, then restore the source and rerun the full suite.
