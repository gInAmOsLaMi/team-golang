---
name: Web Research
description: Research a technical topic using local sources and public web sources, then save cited Markdown and machine-readable source metadata in the project research directory. Load for research, library comparisons, current documentation, and evidence collection.
compatibility: Python 3, public HTTP(S) sources
---

# Web research

Use local source checkouts first, then public documentation when they are insufficient. Save every research result instead of leaving it only in chat.

## Workflow

1. State the question and the evidence needed. Do not start with a preferred conclusion.
2. Check the relevant local repositories, including `ponylang-coding-source` for Pony work.
3. Run `tools/web_research.py` with `--query` for discovery or `--url` for a known source. Add `--title` when it clarifies the topic.
4. Read the saved Markdown and `research/sources.json`. These contain the query, retrieval time, source URLs, downloaded text or errors, and content paths relative to `sources.json`.
5. Cite the source URL for each material claim. Distinguish source facts, inference, and unresolved questions. Record failed downloads instead of replacing them with guesses.
6. Link the research artifact in the project status or design document. Do not treat search-result snippets as proof when the full source was not read.

Example:

```sh
python3 tools/web_research.py \
  --url https://raw.githubusercontent.com/material-components/material-web/main/README.md \
  --title "Material Web Components"
```

For a topic search:

```sh
python3 tools/web_research.py --query "Pony language reference capabilities" --max-results 5 --max-fetch 3
```

Keep research in `research/`, not `temp/`. Do not put credentials, private URLs, or personal data in queries, source files, or logs.
