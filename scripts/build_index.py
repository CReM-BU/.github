#!/usr/bin/env python3
"""Regenerate the Papers table in profile/README.md from each repo's CITATION.cff.

Rationale: a hand-maintained index goes stale the moment someone forgets to
update it. This reads the authoritative source (the CITATION.cff that each paper
repo already needs for its "Cite this repository" button) and rewrites the table
between the INDEX markers. Nobody has to remember anything.

Usage:  GITHUB_TOKEN=... python3 scripts/build_index.py profile/README.md
"""
import json
import os
import re
import sys
import urllib.request

ORG = "CReM-BU"
START = "<!-- PAPER-INDEX:START -->"
END = "<!-- PAPER-INDEX:END -->"
# Repos that are tools, not papers.
TOOLS = {"cellxplorer", "ShinyCell_color", "Vilker_Helper_Files", "paper-template", ".github"}


def api(path):
    req = urllib.request.Request(
        f"https://api.github.com{path}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "crem-index"},
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def citation(repo):
    """Return the parsed CITATION.cff for a repo, or None."""
    try:
        import yaml
    except ImportError:
        sys.exit("pip install pyyaml")
    url = f"https://raw.githubusercontent.com/{ORG}/{repo}/HEAD/CITATION.cff"
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            return yaml.safe_load(r.read())
    except Exception:
        return None


def row(repo, cff):
    pc = (cff or {}).get("preferred-citation") or {}
    title = pc.get("title", "").strip()
    if not title or title.startswith("<"):
        return f"| <sub>Manuscript in preparation</sub> | — | [{repo}](https://github.com/{ORG}/{repo}) | — |"
    doi = pc.get("doi", "")
    year = pc.get("year", "—")
    journal = pc.get("journal", "")
    authors = pc.get("authors") or []
    first = authors[0].get("family-names", "") if authors else ""
    link = f"[{title}](https://doi.org/{doi})" if doi else title
    return (f"| {link}<br><sub>{first} et al., *{journal}*</sub> "
            f"| {year} | [{repo}](https://github.com/{ORG}/{repo}) | |")


def main(readme_path):
    repos = [r["name"] for r in api(f"/orgs/{ORG}/repos?per_page=100")
             if not r["archived"] and r["name"] not in TOOLS]
    rows = []
    for repo in sorted(repos):
        rows.append(row(repo, citation(repo)))

    table = ["| Paper | Year | Repository | Data |", "|---|---|---|---|"] + rows
    block = START + "\n" + "\n".join(table) + "\n" + END

    text = open(readme_path, encoding="utf-8").read()
    if START not in text:
        sys.exit(f"{readme_path} has no {START} marker")
    text = re.sub(re.escape(START) + r".*?" + re.escape(END), block, text, flags=re.S)
    open(readme_path, "w", encoding="utf-8").write(text)
    print(f"wrote {len(rows)} rows to {readme_path}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "profile/README.md")
