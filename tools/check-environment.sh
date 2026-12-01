#!/usr/bin/env bash
set -euo pipefail

script_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
root=${TEAM_GOLANG_ROOT:-$(cd "$script_dir/.." && pwd)}
export TEAM_GOLANG_ROOT="$root"
go_skill_root=${GO_SKILL_ROOT:-"$root/repo/cc-skills-golang/skills"}

for command_name in go python3 opencode; do
  command -v "$command_name" >/dev/null
 done

for executable in \
  "$root/install-team-golang.sh" \
  "$root/team-golang" \
  "$root/tools/ensure-ui-sources.sh" \
  "$root/tools/check-ui-dependencies.sh" \
  "$root/tools/go_dev_mcp.py"; do
  if [ ! -x "$executable" ]; then
    printf 'Required file is not executable: %s\n' "$executable" >&2
    exit 1
  fi
done

for path in \
  "$root/opencode.json" \
  "$root/.opencode/skills/team-golang/SKILL.md" \
  "$root/.opencode/skills/web-ui-ux/SKILL.md" \
  "$root/.opencode/skills/desktop-ui/SKILL.md" \
  "$root/.opencode/skills/web-ui-ux/assets/tokens.css" \
  "$root/tools/go_dev_mcp.py" \
  "$root/repo/opencode-egm/package.json" \
  "$root/repo/opencode-egm/node_modules/@opencode/plugin/package.json" \
  "$root/temp" \
  "$go_skill_root"; do
  if [ ! -e "$path" ]; then
    printf 'Missing required path: %s\n' "$path" >&2
    exit 1
  fi
done

python3 - "$root/opencode.json" <<'PY'
import json
import sys

with open(sys.argv[1], encoding="utf-8") as handle:
    config = json.load(handle)
assert config["plugins"][0]["package"] == "{env:TEAM_GOLANG_ROOT}/repo/opencode-egm"
assert config["mcp"]["servers"]["go-dev"]["type"] == "local"
assert config["mcp"]["servers"]["go-dev"]["command"][-1] == "{env:TEAM_GOLANG_ROOT}/tools/go_dev_mcp.py"
assert config["skills"] == [
    "{env:TEAM_GOLANG_ROOT}/.opencode/skills",
    "{env:TEAM_GOLANG_ROOT}/repo/cc-skills-golang/skills",
]
assert config["experimental"]["subagent_depth"] == 2
assert "provider" not in config
assert "plugin" not in config
print("opencode.json: valid JSON with native V2 fields")
PY

"$root/team-golang" debug config | python3 -c '
import json
from pathlib import Path
import sys

root = Path(sys.argv[1])
sources = json.load(sys.stdin)
project = next(item for item in sources if item.get("path") == str(root / "opencode.json"))
config = project["info"]
assert config["skills"] == [
    str(root / ".opencode" / "skills"),
    str(root / "repo" / "cc-skills-golang" / "skills"),
]
assert config["plugins"][0]["package"] == str(root / "repo" / "opencode-egm")
assert config["mcp"]["servers"]["go-dev"]["command"][-1] == str(root / "tools" / "go_dev_mcp.py")
print("Standalone launcher: skill, plugin, and MCP paths resolved")
' "$root"

python3 - "$root/tools/go_dev_mcp.py" <<'PY'
import ast
import sys

with open(sys.argv[1], encoding="utf-8") as handle:
    ast.parse(handle.read(), filename=sys.argv[1])
print("go_dev_mcp.py: valid Python syntax")
PY

skill_count=$(find "$go_skill_root" -mindepth 1 -maxdepth 1 -type d -name 'golang-*' | wc -l)
if [ "$skill_count" -lt 40 ]; then
  printf 'Expected at least 40 Go skills, found %s\n' "$skill_count" >&2
  exit 1
fi

python3 - "$root" <<'PY'
from pathlib import Path
import re
import sys

root = Path(sys.argv[1])
skills_root = root / ".opencode" / "skills"
required = {
    "team-golang": (),
    "web-research": (),
    "web-ui-ux": ("references/stack.md", "references/checklist.md", "assets/tokens.css"),
    "desktop-ui": ("references/frameworks.md", "references/platforms.md", "references/testing.md"),
    "google-material-ui": ("references/material-design.md", "references/ajax.md", "assets/ajax.js"),
    "icon-svg-design": ("references/svg.md",),
}
for name, supporting_files in required.items():
    skill_file = skills_root / name / "SKILL.md"
    assert skill_file.is_file(), skill_file
    for relative in supporting_files:
        assert (skill_file.parent / relative).is_file(), skill_file.parent / relative

skill_files = list(skills_root.glob("*/SKILL.md"))
for skill_file in skill_files:
    assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", skill_file.parent.name), skill_file
    text = skill_file.read_text(encoding="utf-8")
    assert text.startswith("---\n"), skill_file
    frontmatter = text.split("---", 2)[1]
    assert "name:" in frontmatter, skill_file
    assert "description:" in frontmatter, skill_file
    for relative in re.findall(r"`((?:references|assets)/[^`]+)`", text):
        assert (skill_file.parent / relative).is_file(), skill_file.parent / relative

print(f"Bundle skills discovered and validated: {len(skill_files)}")
PY

if command -v node >/dev/null 2>&1; then
  node --input-type=module --check < "$root/.opencode/skills/google-material-ui/assets/ajax.js"
  printf 'AJAX helper: valid JavaScript module syntax\n'
fi

printf 'Go: '
go version
printf 'OpenCode: '
opencode --version
printf 'Go skills discovered: %s\n' "$skill_count"
printf 'Bundle root: %s\n' "$root"
printf 'Structural checks passed. No project test suite was executed.\n'
