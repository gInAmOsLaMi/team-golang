---
name: Team Golang
description: Route Go development through the Team Golang workflow, the cc-skills-golang catalog, EGM review/resolve, bounded delegation, and Go test confirmation. Load for work in the Team Golang workspace or when the user asks for the TEAMGOLANG process.
compatibility: Linux, Go, Python 3, OpenCode V2, opencode-egm
---

# Team Golang

Read `$TEAM_GOLANG_ROOT/PROCESS.md` for the full workflow and `$TEAM_GOLANG_ROOT/TEAMGOLANG.md` for team assignments.

## Route each task

1. Load `golang-how-to` and its primary plus applicable secondary skills together. Follow project instructions where they add stricter requirements.
2. Select a bounded scope and read the project's instructions, `go.mod`, roadmap, and existing evidence.
3. Run one bounded EGM review and one resolve before implementation. Record exact files, APIs, validation, errors, exclusions, vectors, and focused tests.
4. Delegate at most two coding agents with disjoint file ownership. Use only `subagent1`–`subagent4`; never use primary model. Every Go coding agent loads `golang-how-to` and applicable secondary skills.
5. Format, test, vet, and run the race detector. Use focused tests while iterating and the full suite after integration.
6. Require a counterfactual failure for every new behavior, restore the source, and rerun the full suite.
7. Record actual commands, versions, results, and limits in the project log and `TEAMGOLANG.md`.

Use `$TEAM_GOLANG_ROOT/temp` for scratch artifacts, never `/tmp`. Do not run global MCP registration or edit global OpenCode configuration unless the user requests it.

## Local tools

The `go-dev` MCP provides `go_vet`, `go_race`, and `go_test`, plus filesystem, shell, environment, notification, and web tools. Use the project's documented build commands when they are more specific than the MCP defaults.
