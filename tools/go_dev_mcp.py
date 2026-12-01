#!/usr/bin/env python3
import html, json, os, re, shutil, subprocess, sys, urllib.parse, urllib.request
from html.parser import HTMLParser
from pathlib import Path

BLOCKED_NAMES = {".env", ".git", "id_rsa", "id_ed25519"}
DANGEROUS_PATTERNS = (
    "sudo ", "sudo\t", "su ", "su -", "doas ", "pkexec ",
    "rm -rf", "rm -fr", "rm -r ", "rm --recursive", "shred ", "wipefs ",
    "mkfs", "fdisk ", "parted ", "gdisk ", "dd if=", "dd of=/dev/",
    "mount ", "umount ", "losetup ",
    "shutdown", "reboot", "poweroff", "halt", "init 0", "init 6",
    ":(){", "chmod -r 777", "chown -r",
    "systemctl stop", "systemctl disable", "systemctl mask",
    "nft flush", "iptables -f", "ip link del", "ip addr flush",
    "git push --force", "git push -f", "git reset --hard", "git clean -fd", "git clean -xfd"
)

USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64; rv:130.0) Gecko/20100101 Firefox/130.0"

class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = False
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript", "svg", "header", "footer", "nav"):
            self.skip = True

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "svg", "header", "footer", "nav"):
            self.skip = False

    def handle_data(self, data):
        if not self.skip:
            txt = data.strip()
            if txt:
                self.parts.append(txt)

def ddg_search(query: str, max_results: int = 8) -> str:
    data = urllib.parse.urlencode({"q": query}).encode("utf-8")
    req = urllib.request.Request(
        "https://html.duckduckgo.com",
        data=data,
        headers={"User-Agent": USER_AGENT, "Content-Type": "application/x-www-form-urlencoded"}
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        raw = resp.read().decode("utf-8", errors="replace")

    links = re.findall(r'<a[^>]+class="result__a"[^>]+href="([^"]+)"[^>]*>(.*?)</a>', raw, re.S)
    snippets = re.findall(r'<a[^>]+class="result__snippet"[^>]*>(.*?)</a>', raw, re.S)

    results = []
    for idx, (href, title_html) in enumerate(links[:max_results]):
        parsed = urllib.parse.urlparse(href)
        qs = urllib.parse.parse_qs(parsed.query)
        url = qs.get("uddg", [href])[0]
        title = re.sub(r"<[^>]+>", "", html.unescape(title_html)).strip()
        snip = ""
        if idx < len(snippets):
            snip = re.sub(r"<[^>]+>", "", html.unescape(snippets[idx])).strip()
        results.append(f"{idx + 1}. {title}\n   URL: {url}\n   {snip}")

    return "\n\n".join(results) if results else "No search results found."

def fetch_url(url: str, max_chars: int = 12000) -> str:
    if not url.startswith(("http://", "https://")):
        raise ValueError("URL must start with http:// or https://")
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=20) as resp:
        ctype = resp.headers.get("Content-Type", "")
        raw = resp.read().decode("utf-8", errors="replace")
    if "html" in ctype.lower():
        parser = TextExtractor()
        parser.feed(raw)
        text = "\n".join(parser.parts)
    else:
        text = raw
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    return text[:max_chars] + ("\n...[truncated]" if len(text) > max_chars else "")

def safe_path(path_str: str, cwd: str, write_mode: bool = False) -> Path:
    root = Path(cwd).resolve()
    bundle_root = os.environ.get("TEAM_GOLANG_ROOT", str(Path(__file__).resolve().parents[1]))
    tmp_root = (Path(bundle_root) / "temp").resolve()
    p = Path(path_str)
    target = (p if p.is_absolute() else root / p).resolve()
    if not (target == root or root in target.parents or target == tmp_root or tmp_root in target.parents):
        raise PermissionError(f"Blocked path outside workspace ({root}): {target}")
    if write_mode and any(part in BLOCKED_NAMES or part.endswith((".pem", ".key")) for part in target.parts):
        raise PermissionError(f"Protected sensitive file blocked from write: {target}")
    return target

def run_cmd(cmd: list[str], cwd: str | None = None, timeout: int = 180, filter_build: bool = False) -> dict:
    try:
        proc = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
        lines = (proc.stdout + "\n" + proc.stderr).strip().splitlines()
        if filter_build:
            lines = [l for l in lines if not l.startswith(("Building ", "Writing ", "Generating "))]
        return {"exit_code": proc.returncode, "output": "\n".join(lines[-120:])}
    except Exception as exc:
        return {"exit_code": -1, "output": str(exc)}

def handle_tool(name: str, args: dict) -> str:
    cwd = args.get("cwd") or os.getcwd()
    if name == "fs_list":
        t = safe_path(args.get("path", "."), cwd)
        items = [f"{('DIR' if e.is_dir() else f'FILE({e.stat().st_size}B)'):<14} {e.name}"
                 for e in sorted(t.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))
                 if e.name not in {".git", "build"}]
        return f"Dir: {t}\n" + ("\n".join(items) if items else "(empty)")
    if name == "fs_read":
        t = safe_path(args["path"], cwd)
        lines = t.read_text(encoding="utf-8", errors="replace").splitlines()
        s = max(1, int(args.get("start_line", 1)))
        lim = min(400, int(args.get("limit", 200)))
        chunk = lines[s - 1 : s - 1 + lim]
        return f"File: {t}\n" + "\n".join(f"{i}: {l}" for i, l in enumerate(chunk, start=s))
    if name == "fs_write":
        t = safe_path(args["path"], cwd, write_mode=True)
        t.parent.mkdir(parents=True, exist_ok=True)
        t.write_text(args["content"], encoding="utf-8")
        return f"Wrote {len(args['content'])} bytes to {t}"
    if name == "fs_edit":
        t = safe_path(args["path"], cwd, write_mode=True)
        txt = t.read_text(encoding="utf-8")
        if args["old_text"] not in txt:
            raise ValueError(f"old_text not found in {t}")
        t.write_text(txt.replace(args["old_text"], args["new_text"], 1), encoding="utf-8")
        return f"Updated {t}"
    if name == "fs_search":
        t = safe_path(args.get("path", "."), cwd)
        r = run_cmd(["grep", "-rnI", "--exclude-dir=.git", "--exclude-dir=build", args["pattern"], str(t)], timeout=30)
        return r["output"] or "(no matches)"
    if name == "shell_run":
        safe_path(".", cwd)
        low = args["cmd"].lower()
        if any(bad in low for bad in DANGEROUS_PATTERNS):
            raise PermissionError(f"Blocked potentially destructive command: {args['cmd']}")
        return json.dumps(run_cmd(["bash", "-c", args["cmd"]], cwd=cwd, timeout=int(args.get("timeout", 120))), indent=2)
    if name == "go_vet":
        return json.dumps(run_cmd(["go", "vet", args.get("target", "./...")], cwd=cwd, timeout=120), indent=2)
    if name == "go_race":
        return json.dumps(run_cmd(["go", "test", "-race", args.get("target", "./...")], cwd=cwd, timeout=300), indent=2)
    if name == "go_test":
        if args.get("cmd"):
            res = run_cmd(["bash", "-c", args["cmd"]], cwd=cwd, timeout=300)
        else:
            res = run_cmd(["go", "test", args.get("target", "./...")], cwd=cwd, timeout=300)
        if shutil.which("notify-send"):
            subprocess.run(["notify-send", "-a", "OpenCode", f"Go Test {'PASSED' if res['exit_code']==0 else 'FAILED'}", f"{Path(cwd).name}: exit {res['exit_code']}"], check=False)
        return json.dumps(res, indent=2)
    if name == "sys_env":
        return json.dumps({
            "cwd": cwd,
            "os": run_cmd(["bash", "-c", "cat /etc/fedora-release 2>/dev/null || uname -sr"])["output"],
            "desktop": f"{os.environ.get('XDG_CURRENT_DESKTOP','?')} / {os.environ.get('XDG_SESSION_TYPE','?')}",
            "go": run_cmd(["go", "version"])["output"],
            "tools": {t: bool(shutil.which(t)) for t in ["gopls", "golangci-lint", "govulncheck", "dlv", "staticcheck", "notify-send"]},
            "memory": run_cmd(["free", "-h"])["output"],
            "disk": run_cmd(["df", "-h", cwd])["output"],
        }, indent=2)
    if name == "ports_and_services":
        return json.dumps({"ports": run_cmd(["ss", "-tulpn"])["output"], "user_units": run_cmd(["systemctl", "--user", "list-units", "--type=service", "--state=running", "--no-pager"])["output"]}, indent=2)
    if name == "journal_logs":
        cmd = ["journalctl", "-n", str(min(int(args.get("lines", 50)), 200)), "--no-pager"]
        if args.get("unit"): cmd.extend(["-u", args["unit"]])
        return json.dumps(run_cmd(cmd, timeout=30), indent=2)
    if name == "kde_notify":
        if shutil.which("notify-send"):
            run_cmd(["notify-send", "-a", "OpenCode", args.get("title", "OpenCode"), args.get("body", "Done")], timeout=10)
            return "Notification sent."
        return "notify-send not available."
    if name == "web_search":
        return ddg_search(args["query"], min(int(args.get("max_results", 8)), 15))
    if name == "web_fetch":
        return fetch_url(args["url"], min(int(args.get("max_chars", 12000)), 40000))
    raise ValueError(f"Unknown tool: {name}")
TOOLS = [
    {"name": "fs_list", "description": "List directory contents.", "inputSchema": {"type": "object", "properties": {"cwd": {"type": "string"}, "path": {"type": "string"}}}},
    {"name": "fs_read", "description": "Read file with line numbers.", "inputSchema": {"type": "object", "properties": {"cwd": {"type": "string"}, "path": {"type": "string"}, "start_line": {"type": "integer"}, "limit": {"type": "integer"}}, "required": ["path"]}},
    {"name": "fs_write", "description": "Write content to file.", "inputSchema": {"type": "object", "properties": {"cwd": {"type": "string"}, "path": {"type": "string"}, "content": {"type": "string"}}, "required": ["path", "content"]}},
    {"name": "fs_edit", "description": "Replace old_text with new_text.", "inputSchema": {"type": "object", "properties": {"cwd": {"type": "string"}, "path": {"type": "string"}, "old_text": {"type": "string"}, "new_text": {"type": "string"}}, "required": ["path", "old_text", "new_text"]}},
    {"name": "fs_search", "description": "Grep text pattern in files.", "inputSchema": {"type": "object", "properties": {"cwd": {"type": "string"}, "path": {"type": "string"}, "pattern": {"type": "string"}}, "required": ["pattern"]}},
    {"name": "shell_run", "description": "Run a shell command on the host.", "inputSchema": {"type": "object", "properties": {"cwd": {"type": "string"}, "cmd": {"type": "string"}, "timeout": {"type": "integer"}}, "required": ["cmd"]}},
    {"name": "go_vet", "description": "Run go vet on a package pattern (default ./...).", "inputSchema": {"type": "object", "properties": {"cwd": {"type": "string"}, "target": {"type": "string"}}}},
    {"name": "go_race", "description": "Run Go tests with the race detector on a package pattern (default ./...).", "inputSchema": {"type": "object", "properties": {"cwd": {"type": "string"}, "target": {"type": "string"}}}},
    {"name": "go_test", "description": "Run Go tests with KDE popup (default go test ./...).", "inputSchema": {"type": "object", "properties": {"cwd": {"type": "string"}, "cmd": {"type": "string"}}}},
    {"name": "sys_env", "description": "Check host environment, Go tools, RAM, and disk.", "inputSchema": {"type": "object", "properties": {"cwd": {"type": "string"}}}},
    {"name": "ports_and_services", "description": "Check ss -tulpn and user systemd services.", "inputSchema": {"type": "object", "properties": {}}},
    {"name": "journal_logs", "description": "Read journalctl logs.", "inputSchema": {"type": "object", "properties": {"unit": {"type": "string"}, "lines": {"type": "integer"}}}},
    {"name": "kde_notify", "description": "Send KDE Plasma desktop notification.", "inputSchema": {"type": "object", "properties": {"title": {"type": "string"}, "body": {"type": "string"}}, "required": ["title", "body"]}},
    {"name": "web_search", "description": "Search the web via DuckDuckGo without API keys.", "inputSchema": {"type": "object", "properties": {"query": {"type": "string"}, "max_results": {"type": "integer"}}, "required": ["query"]}},
    {"name": "web_fetch", "description": "Fetch and extract clean text from a web URL.", "inputSchema": {"type": "object", "properties": {"url": {"type": "string"}, "max_chars": {"type": "integer"}}, "required": ["url"]}}
]

def main():
    for line in sys.stdin:
        if not line.strip():
            continue
        req = json.loads(line)
        rid, m = req.get("id"), req.get("method", "")
        if m == "initialize":
            resp = {"jsonrpc": "2.0", "id": rid, "result": {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}}, "serverInfo": {"name": "go-dev-mcp", "version": "1.0.0"}}}
        elif m == "notifications/initialized":
            continue
        elif m == "tools/list":
            resp = {"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}}
        elif m == "tools/call":
            p = req.get("params", {})
            try:
                resp = {"jsonrpc": "2.0", "id": rid, "result": {"content": [{"type": "text", "text": handle_tool(p.get("name", ""), p.get("arguments", {}))}]}}
            except Exception as e:
                resp = {"jsonrpc": "2.0", "id": rid, "result": {"isError": True, "content": [{"type": "text", "text": str(e)}]}}
        else:
            resp = {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"Method not found: {m}"}}
        sys.stdout.write(json.dumps(resp) + "\n")
        sys.stdout.flush()

if __name__ == "__main__":
    main()
