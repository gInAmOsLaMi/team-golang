#!/usr/bin/env python3
"""Fetch web research and save cited Markdown plus source metadata."""

import argparse
import datetime as dt
import html
import json
import re
import sys
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64) TeamResearch/1.0"
RESULT_RE = re.compile(r'<a[^>]+class="result__a"[^>]+href="([^"]+)"[^>]*>(.*?)</a>', re.S)
SNIPPET_RE = re.compile(r'<a[^>]+class="result__snippet"[^>]*>(.*?)</a>', re.S)


class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip_depth = 0
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript", "svg"):
            self.skip_depth += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "svg") and self.skip_depth:
            self.skip_depth -= 1

    def handle_data(self, data):
        if not self.skip_depth and data.strip():
            self.parts.append(data.strip())


def slug(value):
    value = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return value[:80] or "research"


def fetch_url(url, max_chars):
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme not in ("http", "https") or parsed.username or parsed.password:
        raise ValueError("Only public HTTP(S) URLs without embedded credentials are allowed")
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=20) as response:
        content_type = response.headers.get("Content-Type", "")
        raw = response.read(max_chars + 1).decode("utf-8", errors="replace")
    if "html" in content_type.lower():
        parser = TextExtractor()
        parser.feed(raw)
        text = "\n".join(parser.parts)
    else:
        text = raw
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = "\n".join(line.rstrip() for line in text.splitlines()).strip()
    if len(raw) > max_chars:
        text = text[:max_chars] + "\n...[truncated]"
    return text


def search(query, max_results):
    data = urllib.parse.urlencode({"q": query}).encode("utf-8")
    request = urllib.request.Request(
        "https://html.duckduckgo.com",
        data=data,
        headers={"User-Agent": USER_AGENT, "Content-Type": "application/x-www-form-urlencoded"},
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        raw = response.read().decode("utf-8", errors="replace")
    links = RESULT_RE.findall(raw)
    snippets = SNIPPET_RE.findall(raw)
    results = []
    for index, (href, title_html) in enumerate(links[:max_results]):
        parsed = urllib.parse.urlparse(href)
        url = urllib.parse.parse_qs(parsed.query).get("uddg", [href])[0]
        title = re.sub(r"<[^>]+>", "", html.unescape(title_html)).strip()
        snippet = ""
        if index < len(snippets):
            snippet = re.sub(r"<[^>]+>", "", html.unescape(snippets[index])).strip()
        if url.startswith(("http://", "https://")):
            results.append({"title": title or url, "url": url, "snippet": snippet})
    return results


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", default="", help="DuckDuckGo search query")
    parser.add_argument("--url", action="append", default=[], help="Direct source URL; repeatable")
    parser.add_argument("--title", default="", help="Optional title for direct sources")
    parser.add_argument("--out", default="", help="Research output directory")
    parser.add_argument("--max-results", type=int, default=5)
    parser.add_argument("--max-fetch", type=int, default=3)
    parser.add_argument("--max-chars", type=int, default=40000)
    args = parser.parse_args()
    if not args.query and not args.url:
        parser.error("provide --query or at least one --url")

    root = Path(args.out) if args.out else Path(__file__).resolve().parents[1] / "research"
    root.mkdir(parents=True, exist_ok=True)
    sources = search(args.query, args.max_results) if args.query else []
    sources.extend({"title": args.title or url, "url": url, "snippet": "Direct source"} for url in args.url)
    if not sources:
        raise RuntimeError("No research sources found")

    retrieved = dt.datetime.now(dt.timezone.utc).isoformat()
    records = []
    used_names = set()
    for index, source in enumerate(sources[: args.max_fetch], start=1):
        name = slug(source["title"])
        if name in used_names:
            name = f"{name}-{index}"
        used_names.add(name)
        path = root / f"{dt.date.today().isoformat()}-{name}.md"
        try:
            content = fetch_url(source["url"], args.max_chars)
            heading = args.title or source["title"]
            query_line = args.query or "(direct URL)"
            path.write_text(
                f"# {heading}\n\n- Query: {query_line}\n- Source: <{source['url']}>\n- Retrieved: {retrieved}\n\n{content}\n",
                encoding="utf-8",
            )
            records.append({**source, "content_file": path.name, "retrieved_at": retrieved})
        except Exception as exc:
            path = root / f"{dt.date.today().isoformat()}-{name}-error.md"
            path.write_text(
                f"# Research fetch failed\n\n- Query: {args.query or '(direct URL)'}\n- Source: <{source['url']}>\n- Retrieved: {retrieved}\n- Error: {exc}\n",
                encoding="utf-8",
            )
            records.append({**source, "error_file": path.name, "error": str(exc), "retrieved_at": retrieved})

    metadata_path = root / "sources.json"
    if metadata_path.exists():
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    else:
        metadata = []
    metadata.append({"query": args.query, "title": args.title, "retrieved_at": retrieved, "results": records})
    write_json(metadata_path, metadata)
    print(json.dumps({"metadata": str(metadata_path), "sources": records}, indent=2, ensure_ascii=False))
    if not any("content_file" in record for record in records):
        raise RuntimeError("Every research source failed to download")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"web_research: {exc}", file=sys.stderr)
        sys.exit(1)
