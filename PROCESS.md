# TEAMGOLANG development and test-confirmation process

This document defines the shared Go development workflow and its supporting tools. Project source is not part of the bundle.

## Current verified checkpoint

The bundle was created on 2026-12-01. Read `docs/STATUS.md` for actual validation results. A successful bundle check establishes configuration and tool availability only; it does not establish project correctness.

## Development cycle

1. **Select a bounded scope.** Read the project instructions, `go.mod`, roadmap, current status, and open decisions. Do not implement against an unavailable provider, unratified storage/network policy, or guessed public API.
2. **Load the required skills.** Load `golang-how-to` and the primary plus applicable secondary skills for the task. Load `team-golang` when using this process. Use local source and package documentation before web research; web search is allowed when needed. Save cited research results under `research/` using `web-research`.
3. **Run one bounded review.** Identify concrete blockers and corrections. For a design document, use `egm-review` with the appropriate bounded preset and `egm-design` for adversarial review. Do not start an open-ended review loop.
4. **Run one resolve.** Use `egm-resolve` to classify findings as `CONTEST`, `ESCALATE`, `PROPOSE FIX`, or `DECLINE`. Before coding, record exact filenames, public APIs and types, validation and error behavior, independent vectors, exclusions, and focused test names. Write the annotated report in the project and apply only accepted fixes.
5. **Delegate no more than two coding agents.** Use water-associated Visayas/Mindanao engkanto codenames and disjoint file ownership. New subagents use only `subagent1`–`subagent4`. Every Go coding agent loads `golang-how-to` and applicable secondary skills. Record assignments and outcomes in the project's `.opencode/agent-log.md` and `TEAMGOLANG.md`.
6. **Handle failures deliberately.** Retry transient model/API/RPM failures one at a time after 90 seconds without duplicate sessions. Diagnose compiler, test, race, and lint failures normally rather than retrying blindly.
7. **Integrate and verify.** Format with `gofmt -s -w .`, run `go test ./...`, and run each new focused test with `go test ./path/to/package -run '^TestName$' -count=1`. Run `go vet ./...` and `go test -race ./...` for the final suite. Use `go test -tags=integration ./...` when integration tests are tagged. Run `golangci-lint run ./...` when configured.
8. **Check counterfactuals.** Mutate each new behavior in a focused test, require the expected failure, restore the source, and rerun the full suite and existing example. A passing counterfactual indicates weak evidence or a redundant guard and must be explained.
9. **Record only verified results.** Update project status, evidence, research notes, release notes, and team logs without promoting a spike to a completed roadmap step. Include actual Go version, commands, and unresolved limits.
10. **Complete the project before celebration.** A green component is not project completion. Play audio only after the overall project meets its acceptance gates.

## Test policy

- Use named table-driven subtests for variant behavior. Keep tests independent and runnable in any order.
- Use `t.Parallel()` where it is safe and useful. Do not share `*testing.T` or assertion state incorrectly between parent and subtests.
- Put `_test.go` files beside the code under test and name them after the source file. Use `testdata/` for fixtures.
- Separate slow or external integration tests with `//go:build integration`. Do not require live services for unit tests.
- Use `go test -race ./...` for concurrent code and final verification. Use goroutine leak detection where the lifecycle warrants it.
- Measure performance before optimizing. Use Go benchmarks and `benchstat` for comparisons; do not claim improvements from intuition.
- Run `govulncheck ./...` after dependency changes or before a security-sensitive release. A scan does not replace code-level threat review.

## EGM boundary

Use one bounded review and one resolve per development cycle. Reviewer agents are read-only leaves. The orchestrator integrates accepted edits. Large briefs, design drafts, and reports belong in the project, not in chat. Use the question tool for every EGM gate, one question per call, and continue after the answer rather than ending the turn to wait.

See `docs/EGM.md` for stage mapping and `docs/SKILLS.md` for Go skill routing.

## Reusable capability changes

1. Keep project-specific constraints in the project.
2. Add a unique lowercase skill directory with a clear trigger description.
3. Add installation resources under `tools`, excluding projects, generated files, and credentials.
4. Update this process and the bundle README.
5. Validate commands on a clean path and record limits.
6. Point to shared instructions instead of copying a long workflow into every project.

## Bundle validation

Run:

```sh
cd $TEAM_GOLANG_ROOT
make check
```

The check covers JSON and Python syntax, required paths, the Go skill catalog, and tool versions. It does not run a project suite.

## Optional project confirmation

Use the project's pinned environment when reproducible confirmation is required. Record the image or environment identity, Go version, command, and result. Do not substitute the Pony `teamginamos/test-confirmation` image and do not invent a Go image tag.

## Source and tool resources

- Go skill catalog: `$TEAM_GOLANG_ROOT/repo/cc-skills-golang/skills` (linked from the verified system checkout or cloned when missing)
- Bundle root: `$TEAM_GOLANG_ROOT`
- Temporary artifacts: `$TEAM_GOLANG_ROOT/temp`
- Go MCP: `$TEAM_GOLANG_ROOT/tools/go_dev_mcp.py`
- EGM: `$TEAM_GOLANG_ROOT/repo/opencode-egm`, loaded from the local `plugins` package path with its dependency tree
