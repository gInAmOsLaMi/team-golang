#!/usr/bin/env bash
set -euo pipefail

source_root=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
target_root=$source_root
register_mcp=false
skip_sources=false
skip_system_deps=false

usage() {
  cat <<'EOF'
Usage: ./install-team-golang.sh [options]

Install Team Golang, its source checkouts, Go tools, and native dependencies.

--prefix PATH       Install into a new or empty directory instead of this bundle.
--skip-sources      Do not clone missing source repositories.
--skip-system-deps  Do not install Go tools or operating-system packages.
--register-mcp      Register go-dev globally with the OpenCode CLI.
-h, --help          Show this help.
EOF
}

while [ "$#" -gt 0 ]; do
  case "$1" in
    --prefix)
      [ "$#" -ge 2 ] || { printf '--prefix requires a path\n' >&2; exit 2; }
      target_root=$2
      shift 2
      ;;
    --skip-sources)
      skip_sources=true
      shift
      ;;
    --skip-system-deps)
      skip_system_deps=true
      shift
      ;;
    --register-mcp)
      register_mcp=true
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      printf 'Unknown option: %s\n' "$1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

if [ "$(uname -s)" != "Linux" ]; then
  printf 'Team Golang installation requires Linux.\n' >&2
  exit 1
fi

for command_name in bash git go python3 opencode tar; do
  if ! command -v "$command_name" >/dev/null 2>&1; then
    printf 'Required command not found: %s\n' "$command_name" >&2
    exit 1
  fi
done

minimum_go=go1.26.0
current_go=$(go env GOVERSION)
if [ "$(printf '%s\n' "$minimum_go" "$current_go" | sort -V | head -n1)" != "$minimum_go" ]; then
  printf 'Go 1.26 or newer is required for the selected UI tools; found %s\n' "$current_go" >&2
  exit 1
fi

if [ "$target_root" != "$source_root" ]; then
  if [ -e "$target_root" ] && [ ! -d "$target_root" ]; then
    printf 'Installation prefix is not a directory: %s\n' "$target_root" >&2
    exit 1
  fi
  if [ -d "$target_root" ] && [ -n "$(ls -A "$target_root")" ]; then
    printf 'Installation prefix must be new or empty: %s\n' "$target_root" >&2
    exit 1
  fi
  mkdir -p "$target_root"
  (cd "$source_root" && tar --exclude='./temp' --exclude='./.git' -cf - .) | tar -xf - -C "$target_root"
fi

export TEAM_GOLANG_ROOT="$target_root"
export PATH="$target_root/tools/bin:$PATH"
mkdir -p "$target_root/temp" "$target_root/tools/bin"

cat > "$target_root/team-golang" <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
script_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
export TEAM_GOLANG_ROOT="$script_dir"
export PATH="$script_dir/tools/bin:$PATH"
exec opencode "$@"
EOF

chmod +x \
  "$target_root/team-golang" \
  "$target_root/tools/check-environment.sh" \
  "$target_root/tools/check-ui-dependencies.sh" \
  "$target_root/tools/ensure-ui-sources.sh" \
  "$target_root/tools/go_dev_mcp.py"

run_as_root() {
  if [ "$(id -u)" -eq 0 ]; then
    "$@"
  elif command -v sudo >/dev/null 2>&1 && sudo -n true 2>/dev/null; then
    sudo -n "$@"
  elif command -v pkexec >/dev/null 2>&1; then
    pkexec "$@"
  else
    printf 'Root privileges are required for system packages. Authenticate with sudo -v and rerun, or use --skip-system-deps.\n' >&2
    exit 1
  fi
}

install_go_tools() {
  printf 'Installing Go tools into %s/tools/bin\n' "$target_root"
  GOBIN="$target_root/tools/bin" go install github.com/wailsapp/wails/v3/cmd/wails3@v3.0.0
  GOBIN="$target_root/tools/bin" go install github.com/a-h/templ/cmd/templ@v0.3.1118
  GOBIN="$target_root/tools/bin" go install github.com/golangci/golangci-lint/v2/cmd/golangci-lint@latest
  GOBIN="$target_root/tools/bin" go install golang.org/x/vuln/cmd/govulncheck@latest
  GOBIN="$target_root/tools/bin" go install golang.org/x/tools/gopls@latest
}

install_system_dependencies() {
  if command -v apt-get >/dev/null 2>&1; then
    run_as_root apt-get update
    run_as_root env DEBIAN_FRONTEND=noninteractive apt-get install -y \
      build-essential pkg-config nodejs npm \
      libgtk-4-dev libwebkitgtk-6.0-dev \
      libwayland-dev libx11-dev libx11-xcb-dev libxkbcommon-x11-dev \
      libgles2-mesa-dev libegl1-mesa-dev libffi-dev libxcursor-dev libvulkan-dev
  elif command -v dnf >/dev/null 2>&1; then
    run_as_root dnf install -y \
      gcc pkg-config nodejs npm gtk4-devel webkitgtk6.0-devel \
      wayland-devel libX11-devel libxkbcommon-x11-devel \
      mesa-libGLES-devel mesa-libEGL-devel libXcursor-devel vulkan-headers
  elif command -v pacman >/dev/null 2>&1; then
    run_as_root pacman -S --needed --noconfirm \
      base-devel pkgconf nodejs npm gtk4 webkitgtk-6.0 \
      wayland libx11 libxkbcommon-x11 mesa libxcursor vulkan-headers
  elif command -v zypper >/dev/null 2>&1; then
    run_as_root zypper --non-interactive install --no-recommends \
      gcc pkg-config nodejs npm gtk4-devel webkitgtk-6_0-devel \
      wayland-devel libX11-devel libxkbcommon-x11-devel \
      Mesa-libGLES-devel Mesa-libEGL-devel libXcursor-devel vulkan-headers
  elif command -v apk >/dev/null 2>&1; then
    run_as_root apk add \
      build-base pkgconf nodejs npm gtk4-dev webkitgtk-6.0-dev \
      wayland-dev libx11-dev libxkbcommon-x11 mesa-dev libxcursor-dev vulkan-headers
  else
    printf 'Unsupported package manager. Install the native dependencies using docs/NATIVE-DEPS.md, then rerun with --skip-system-deps.\n' >&2
    exit 1
  fi
}

if [ "$skip_system_deps" = false ]; then
  if "$target_root/tools/check-ui-dependencies.sh" | grep '^MISSING' >/dev/null; then
    install_system_dependencies
  fi
  install_go_tools
fi

if [ "$skip_sources" = false ]; then
  "$target_root/tools/ensure-ui-sources.sh"
fi

"$target_root/tools/check-environment.sh"
"$target_root/tools/check-ui-dependencies.sh"
"$target_root/tools/bin/wails3" doctor

if [ "$register_mcp" = true ]; then
  opencode mcp add go-dev --global -- python3 "$target_root/tools/go_dev_mcp.py"
  opencode mcp list
fi

printf '\nTeam Golang is installed at: %s\n' "$target_root"
printf 'Start OpenCode with: %s/team-golang\n' "$target_root"
printf 'Check native UI dependencies with: make -C %s check-ui\n' "$target_root"
if [ "$register_mcp" = false ]; then
  printf 'No global MCP registration was changed.\n'
fi
