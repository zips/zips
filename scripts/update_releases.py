"""Keep three parts of README.md current: the activity line, the language badges and the "Latest releases" list.

All three are built from the account's public repositories. Run by
.github/workflows/releases.yml. Standard library only.
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter

USER = "zips"
SHOWN = 8


def request(path: str):
    """Return (decoded JSON, Link header) for one API call, or (None, "") when it does not exist."""
    call = urllib.request.Request(f"https://api.github.com{path}", headers={"Accept": "application/vnd.github+json", "User-Agent": f"{USER}-profile"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        call.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(call, timeout=30) as response:
            return json.load(response), response.headers.get("Link", "")
    except urllib.error.HTTPError as error:
        if error.code in (404, 409):  # 409 is an empty repository
            return None, ""
        raise


def commit_count(repo: str, fetch=request) -> int:
    """Commits on the default branch. One per page, so the last page number is the count."""
    commits, link = fetch(f"/repos/{USER}/{repo}/commits?per_page=1")
    last = re.search(r'[?&]page=(\d+)>; rel="last"', link)
    return int(last.group(1)) if last else len(commits or [])


def gather(fetch=request) -> tuple[list[dict], dict]:
    repos, _ = fetch(f"/users/{USER}/repos?per_page=100&type=owner")
    repos = [r for r in repos or [] if not r.get("fork") and not r.get("archived") and r["name"] != USER]
    releases = []
    for repo in repos:
        release, _ = fetch(f"/repos/{USER}/{repo['name']}/releases/latest")
        if release and not release.get("draft"):
            releases.append({"repo": repo["name"], "tag": release["tag_name"], "url": release["html_url"], "date": release["published_at"][:10], "when": release["published_at"]})
    releases.sort(key=lambda r: r["when"], reverse=True)
    languages = [name for name, _ in Counter(r["language"] for r in repos if r.get("language")).most_common()]
    stats = {"repos": len(repos), "commits": sum(commit_count(r["name"], fetch) for r in repos), "languages": languages}
    return releases[:SHOWN], stats


# Badge colour and Simple Icons logo for each language GitHub reports. Unknown languages get a plain badge.
BADGES = {
    "Python": ("3776AB", "python"),
    "TypeScript": ("3178C6", "typescript"),
    "JavaScript": ("F7DF1E", "javascript"),
    "Go": ("00ADD8", "go"),
    "Rust": ("000000", "rust"),
    "C": ("A8B9CC", "c"),
    "C++": ("00599C", "cplusplus"),
    "C#": ("512BD4", "dotnet"),
    "Kotlin": ("7F52FF", "kotlin"),
    "Java": ("ED8B00", "openjdk"),
    "Swift": ("F05138", "swift"),
    "Ruby": ("CC342D", "ruby"),
    "PHP": ("777BB4", "php"),
    "Dart": ("0175C2", "dart"),
    "Elixir": ("4B275F", "elixir"),
    "Zig": ("F7A41D", "zig"),
    "Lua": ("2C2D72", "lua"),
    "Haskell": ("5D4F85", "haskell"),
    "R": ("276DC3", "r"),
    "Scala": ("DC322F", "scala"),
    "Shell": ("4EAA25", "gnubash"),
    "HTML": ("E34F26", "html5"),
    "CSS": ("1572B6", "css"),
}


def render_badges(languages: list[str]) -> str:
    lines = []
    for name in languages:
        color, logo = BADGES.get(name, ("555555", ""))
        label = urllib.parse.quote(name.replace("-", "--").replace("_", "__"), safe="")
        icon = f"?logo={logo}&logoColor=white" if logo else ""
        lines.append(f"![{name}](https://img.shields.io/badge/{label}-{color}{icon})")
    return "\n".join(lines)


def render_releases(releases: list[dict]) -> str:
    return "\n".join(f"- [{r['repo']} {r['tag'].lstrip('v')}]({r['url']})" for r in releases)


def render_stats(stats: dict) -> str:
    names = stats["languages"]
    listed = names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1] if names else ""
    line = f"**{stats['commits']:,} commits** across **{stats['repos']} public projects**"
    return line + (f", written in {listed}." if listed else ".")


def replace(readme: str, name: str, block: str) -> str:
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if not pattern.search(readme):
        raise SystemExit(f"README.md has no {start} ... {end} markers")
    return pattern.sub(lambda _: f"{start}\n{block}\n{end}", readme, count=1)


def main() -> int:
    releases, stats = gather()
    if not stats["repos"]:
        print("no repositories found; leaving README.md alone", file=sys.stderr)
        return 0
    with open("README.md", encoding="utf-8") as handle:
        before = handle.read()
    after = replace(before, "stats", render_stats(stats))
    if "<!-- languages:start -->" in after:
        after = replace(after, "languages", render_badges(stats["languages"]))
    if releases:
        after = replace(after, "releases", render_releases(releases))
    if after != before:
        with open("README.md", "w", encoding="utf-8") as handle:
            handle.write(after)
    print(f"{stats['commits']} commits, {stats['repos']} projects, {len(releases)} releases; README {'updated' if after != before else 'unchanged'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
