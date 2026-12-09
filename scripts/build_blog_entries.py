"""Merge Dev.to articles and GitHub Pages posts into docs/_data/blog_entries.json.

Dev.to articles come from devto_posts.json (written by update_devto.py).
GitHub Pages posts come from docs/_posts. A repo post that links to its Dev.to
article is skipped, because the Dev.to article already appears in the list.
The list is sorted by date, newest first; the NEW_COUNT most recent get the NEW badge.
"""
import glob
import json
import os
import re

DEVTO = "docs/_data/devto_posts.json"
OUT = "docs/_data/blog_entries.json"
POSTS = "docs/_posts"
NEW_COUNT = 5


def front_matter(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    block = m.group(1) if m else ""
    data = {"links": []}
    for line in block.splitlines():
        if line.startswith("title:"):
            data["title"] = line.split(":", 1)[1].strip().strip('"')
        elif line.startswith("external_url:"):
            data["external_url"] = line.split(":", 1)[1].strip().strip('"')
        elif line.startswith("  - url:"):
            data["links"].append(line.split(":", 1)[1].strip().strip('"'))
    return data


def repo_posts():
    items = []
    for path in sorted(glob.glob(os.path.join(POSTS, "*.md"))):
        name = os.path.basename(path)
        m = re.match(r"(\d{4})-(\d{2})-(\d{2})-(.+)\.md$", name)
        if not m:
            continue
        y, mo, d, slug = m.groups()
        fm = front_matter(path)
        if any("dev.to" in u for u in fm["links"]) or "dev.to" in fm.get("external_url", ""):
            continue  # already listed as a Dev.to article
        items.append({
            "title": fm.get("title", slug),
            "url": f"/blog/{y}/{mo}/{d}/{slug}/",
            "date": f"{y}-{mo}-{d}",
            "external": False,
        })
    return items


def main():
    with open(DEVTO, encoding="utf-8") as f:
        devto = json.load(f)
    # Dev.to has several copies of some articles; keep only the newest copy of each title.
    seen = set()
    entries = []
    for a in sorted(devto, key=lambda a: a["date"], reverse=True):
        key = a["title"].strip().lower()
        if key in seen:
            continue
        seen.add(key)
        entries.append({"title": a["title"], "url": a["url"], "date": a["date"], "external": True})
    entries += repo_posts()
    entries.sort(key=lambda e: e["date"], reverse=True)
    for i, e in enumerate(entries):
        e["new"] = i < NEW_COUNT
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"{len(entries)} blog entries written to {OUT}")


if __name__ == "__main__":
    main()
