#!/usr/bin/env bash
set -euo pipefail

script_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
root=${TEAM_GOLANG_ROOT:-$(cd "$script_dir/.." && pwd)}
export PATH="$root/tools/bin:$PATH"

printf 'UI dependency report (detection only; no packages are changed by this report)\n'

for command_name in go node npm wails3 templ golangci-lint govulncheck gopls gcc pkg-config; do
  if command -v "$command_name" >/dev/null 2>&1; then
    printf 'FOUND command: %s\n' "$command_name"
  else
    printf 'MISSING command: %s\n' "$command_name"
  fi
done

if command -v pkg-config >/dev/null 2>&1; then
  for module in wayland-client x11 xkbcommon glesv2 egl; do
    if pkg-config --exists "$module"; then
      printf 'FOUND pkg-config: %s\n' "$module"
    else
      printf 'MISSING pkg-config: %s\n' "$module"
    fi
  done

  if pkg-config --exists gtk4; then
    printf 'FOUND pkg-config: gtk4\n'
  else
    printf 'MISSING pkg-config: gtk4\n'
  fi
  if pkg-config --exists webkitgtk-6.0; then
    printf 'FOUND pkg-config: webkitgtk-6.0\n'
  else
    printf 'MISSING pkg-config: webkitgtk-6.0\n'
  fi
fi

printf 'Use the current Wails, Fyne, and Gio installation guides for the target distribution. Missing items here do not invalidate the reference sources or the Go-only MCP checks.\n'
