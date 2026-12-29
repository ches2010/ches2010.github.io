#!/usr/bin/env python3
"""Fetch public repos for ches2010 and write _data/repos.json."""
import json
import os
import urllib.request

OWNER = os.environ.get("GITHUB_REPOSITORY_OWNER", "ches2010")
EXCLUDE = {"ches2010.github.io"}
# Forked repos that should still appear in the navigation page.
INCLUDE_FORKS = {"tvbox"}

LANG_COLORS = {
    "Python": "#3572A5",
    "Shell": "#89e051",
    "JavaScript": "#f1e05a",
    "TypeScript": "#3178c6",
    "Go": "#00ADD8",
    "Rust": "#dea584",
    "C": "#555555",
    "C++": "#f34b7d",
    "C#": "#178600",
    "Java": "#b07219",
    "Kotlin": "#A97BFF",
    "Swift": "#F05138",
    "Dart": "#00B4AB",
    "Ruby": "#701516",
    "PHP": "#4F5D95",
    "HTML": "#e34c26",
    "CSS": "#563d7c",
    "SCSS": "#c6538c",
    "Vue": "#41b883",
    "Dockerfile": "#384d54",
    "Jupyter Notebook": "#DA5B0B",
    "Makefile": "#427819",
    "PowerShell": "#012456",
    "Lua": "#000080",
}


def api(path):
    url = f"https://api.github.com{path}"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "ches2010-pages-bot",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def get_pages_url(owner, repo):
    """Return the GitHub Pages URL for a repo, or empty string."""
    try:
        data = api(f"/repos/{owner}/{repo}/pages")
        return data.get("html_url") or ""
    except Exception:
        return ""


def main():
    repos = []
    page = 1
    while True:
        batch = api(
            f"/users/{OWNER}/repos?per_page=100&page={page}&sort=updated&direction=desc"
        )
        if not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1

    items = []
    for r in repos:
        if r.get("name") in EXCLUDE:
            continue
        if r.get("fork") and r.get("name") not in INCLUDE_FORKS:
            continue
        lang = r.get("language") or ""
        items.append(
            {
                "name": r.get("name"),
                "full_name": r.get("full_name"),
                "description": r.get("description") or "",
                "html_url": r.get("html_url"),
                "homepage": r.get("homepage") or "",
                "has_pages": bool(r.get("has_pages")),
                "pages_url": get_pages_url(OWNER, r.get("name")) if r.get("has_pages") else "",
                "language": lang,
                "language_color": LANG_COLORS.get(lang, "#8b949e"),
                "stargazers_count": r.get("stargazers_count", 0),
                "forks_count": r.get("forks_count", 0),
                "updated_at": r.get("updated_at", ""),
                "archived": r.get("archived", False),
                "topics": r.get("topics", []),
            }
        )

    items.sort(key=lambda x: x["updated_at"], reverse=True)

    os.makedirs("_data", exist_ok=True)
    with open("_data/repos.json", "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"Wrote {len(items)} repos to _data/repos.json")


if __name__ == "__main__":
    main()
