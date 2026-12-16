"""Rewrite the "Latest releases" list in README.md from the account's public releases.

Run by .github/workflows/releases.yml. Standard library only.
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request

USER = "zips"
SHOWN = 8
START, END = "<!-- releases:start -->", "<!-- releases:end -->"


def get(path: str):
    request = urllib.request.Request(f"https://api.github.com{path}", headers={"Accept": "application/vnd.github+json", "User-Agent": f"{USER}-profile"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return None
        raise


def latest_releases(fetch=get) -> list[dict]:
    releases = []
    for repo in fetch(f"/users/{USER}/repos?per_page=100&type=owner") or []:
        if repo.get("fork") or repo.get("archived") or repo["name"] == USER:
            continue
        release = fetch(f"/repos/{USER}/{repo['name']}/releases/latest")
        if release and not release.get("draft"):
            releases.append({"repo": repo["name"], "tag": release["tag_name"], "url": release["html_url"], "date": release["published_at"][:10], "about": repo.get("description") or ""})
    return sorted(releases, key=lambda r: (r["date"], r["repo"]), reverse=True)[:SHOWN]


def render(releases: list[dict]) -> str:
    return "\n".join(f"- [{r['repo']} {r['tag'].lstrip('v')}]({r['url']}) - {r['date']}" for r in releases)


def update(readme: str, block: str) -> str:
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(readme):
        raise SystemExit(f"README.md has no {START} ... {END} markers")
    return pattern.sub(lambda _: f"{START}\n{block}\n{END}", readme, count=1)


def main() -> int:
    releases = latest_releases()
    if not releases:
        print("no releases found; leaving README.md alone", file=sys.stderr)
        return 0
    with open("README.md", encoding="utf-8") as handle:
        before = handle.read()
    after = update(before, render(releases))
    if after != before:
        with open("README.md", "w", encoding="utf-8") as handle:
            handle.write(after)
    print(f"{len(releases)} releases listed; README {'updated' if after != before else 'unchanged'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
