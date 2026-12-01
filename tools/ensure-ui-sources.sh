#!/usr/bin/env bash
set -euo pipefail

script_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
root=${TEAM_GOLANG_ROOT:-$(cd "$script_dir/.." && pwd)}
export TEAM_GOLANG_ROOT="$root"
repo_root="$root/repo"
catalog_root=${GO_SKILL_SYSTEM_ROOT:-"$HOME/.opencode/skills/cc-skills-golang"}
mkdir -p "$repo_root"

clone_repo() {
  local name=$1
  local url=$2
  local ref=$3
  local destination="$repo_root/$name"

  if [ -d "$destination/.git" ]; then
    printf '%s: present; skipping\n' "$name"
    return
  fi
  if [ -e "$destination" ]; then
    printf '%s exists but is not a Git checkout; refusing to replace it\n' "$destination" >&2
    exit 1
  fi

  if [ "$ref" = "main" ]; then
    git clone --depth 1 "$url" "$destination"
  else
    git clone --depth 1 --branch "$ref" "$url" "$destination"
  fi
}

catalog_link="$repo_root/cc-skills-golang"
if [ -L "$catalog_link" ]; then
  rm "$catalog_link"
fi

if [ -e "$catalog_link" ]; then
  printf 'cc-skills-golang: present; skipping\n'
elif [ -d "$catalog_root/.git" ] && \
     [ "$(git -C "$catalog_root" remote get-url origin)" = "https://github.com/samber/cc-skills-golang.git" ]; then
  cp -a "$catalog_root" "$catalog_link"
  printf 'cc-skills-golang: copied existing catalog from %s\n' "$catalog_root"
else
  clone_repo cc-skills-golang https://github.com/samber/cc-skills-golang.git main
fi

clone_repo opencode-egm https://github.com/AzadKshitij/opencode-egm.git main

if [ ! -f "$repo_root/opencode-egm/node_modules/@opencode/plugin/package.json" ]; then
  egm_package=$(find "$HOME/.cache/opencode/npm" -path '*/node_modules/opencode-egm/package.json' -print -quit)
  if [ -n "$egm_package" ]; then
    egm_dir=$(dirname "$egm_package")
    cache_root=$(dirname "$egm_dir")
    mkdir -p "$repo_root/opencode-egm/node_modules"
    cp -a "$cache_root/." "$repo_root/opencode-egm/node_modules/"
    rm -rf "$repo_root/opencode-egm/node_modules/opencode-egm"
    printf 'opencode-egm: copied installed dependency tree\n'
  elif command -v npm >/dev/null 2>&1; then
    (cd "$repo_root/opencode-egm" && npm install --ignore-scripts)
  else
    printf 'opencode-egm dependencies are missing. Install Node.js/npm and run npm install --ignore-scripts in %s/opencode-egm\n' "$repo_root" >&2
    exit 1
  fi
fi

clone_repo wails https://github.com/wailsapp/wails.git v3.0.0
clone_repo fyne https://github.com/fyne-io/fyne.git v2.8.3
clone_repo gio https://git.sr.ht/~eliasnaur/gio v0.10.3
clone_repo templ https://github.com/a-h/templ.git v0.3.1118
clone_repo htmx https://github.com/bigskysoftware/htmx.git v2.0.11
clone_repo tailwindcss https://github.com/tailwindlabs/tailwindcss.git v4.3.5
clone_repo react https://github.com/facebook/react.git v19.3.1
clone_repo vite https://github.com/vitejs/vite.git v8.4.0
clone_repo TypeScript https://github.com/microsoft/TypeScript.git v7.0.2
clone_repo material-web https://github.com/material-components/material-web.git main

if [ -f "$root/docs/source-repositories.tsv" ]; then
  while IFS=$'\t' read -r kind name url commit; do
    destination="$repo_root/$name"
    if [ -d "$destination/.git" ]; then
      continue
    fi
    if [ -e "$destination" ]; then
      printf '%s exists but is not a Git checkout; refusing to replace it\n' "$destination" >&2
      exit 1
    fi
    git clone --depth 1 "$url" "$destination"
    git -C "$destination" fetch --depth 1 origin "$commit"
    git -C "$destination" checkout --detach "$commit"
  done < <(tail -n +2 "$root/docs/source-repositories.tsv")
fi

{
  printf '# UI source manifest\n\n'
  printf 'Generated on %s. Existing checkouts are preserved; missing sources are cloned with depth 1.\n\n' "$(date -u +%F)"
  printf '| Source | Commit |\n|---|---|\n'
  for name in cc-skills-golang opencode-egm wails fyne gio templ htmx tailwindcss react vite TypeScript material-web; do
    printf '| %s | `%s` |\n' "$name" "$(git -C "$repo_root/$name" rev-parse HEAD)"
  done
  printf '\nThese are reference checkouts, not proof that native dependencies or application build tests are installed.\n'
} > "$repo_root/MANIFEST.md"

printf 'UI source manifest written to %s\n' "$repo_root/MANIFEST.md"
