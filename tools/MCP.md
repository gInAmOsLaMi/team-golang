# go-dev MCP

`go_dev_mcp.py` is the Team Golang local MCP stdio server. It exposes 15 filesystem, shell, Go, environment, notification, and web tools. It requires Python 3 and has no API-key requirement.

## Go tools

- `go_vet`: runs `go vet` on `target`, defaulting to `./...`.
- `go_race`: runs `go test -race` on `target`, defaulting to `./...`.
- `go_test`: runs `cmd` through Bash, defaulting to `go test ./...`, and sends a desktop notification when `notify-send` is available.

Use the project's documented test command when it has a different build or integration workflow. These calls are not a security sandbox; they use the current user's permissions.

## Other tools

The server also provides `fs_list`, `fs_read`, `fs_write`, `fs_edit`, `fs_search`, `shell_run`, `sys_env`, `ports_and_services`, `journal_logs`, `kde_notify`, `web_search`, and `web_fetch`.

Filesystem calls allow the active workspace and `$TEAM_GOLANG_ROOT/temp`. Writes reject `.env`, `.git`, common private-key filenames, and `.pem`/`.key` paths. Do not put credentials in tool arguments or logs.

## Register globally

Registration is optional. The bundle's parent `opencode.json` starts the server for covered projects. To make it global:

```sh
opencode mcp add go-dev --global -- python3 $TEAM_GOLANG_ROOT/tools/go_dev_mcp.py
opencode mcp list
```

Do not register a duplicate `go-dev` server. A successful `opencode mcp list` reports `go-dev connected` after the server starts.

## Direct protocol check

From the bundle root:

```sh
make protocol-check
```

The check sends `initialize` and `tools/list` over stdio. Expected results identify `go-dev-mcp` version `1.0.0` and list 15 tools.
