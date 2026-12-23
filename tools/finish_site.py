#!/usr/bin/env python3
# Description: Adds link previews, a useful 404 page and keyboard fixes to the built site.
"""finish_site.py: last touches on the built HTML. Run after `zensical build`.

  * adds Open Graph / Twitter tags, so shared links show a title, summary and image
  * replaces the bare 404 page with links back into the site
  * takes code line numbers out of the Tab order (they stay clickable)

The same file is used by documentation-and-cheat-sheets and
linux-environment-automation: change both copies.
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

SITE = Path(sys.argv[1] if len(sys.argv) > 1 else "site")
CARD = "assets/social-card.png"  # 1200x630


def config_value(key: str) -> str:
    for line in Path("mkdocs.yml").read_text(encoding="utf-8").splitlines():
        if line.startswith(f"{key}:"):
            return line.split(":", 1)[1].strip().strip("'\"")
    return ""


SITE_NAME = config_value("site_name")
SITE_URL = config_value("site_url").rstrip("/") + "/"
BASE_PATH = urlparse(SITE_URL).path

TITLE_RE = re.compile(r"<title>(.*?)</title>", re.DOTALL)
DESC_RE = re.compile(r'<meta name="description" content="([^"]*)"')
CANONICAL_RE = re.compile(r'<link rel="canonical" href="([^"]*)"')
# Links on the line numbers and the empty anchors in the code, but not links in the text to a line
LINE_LINK_RE = re.compile(r'(?<=<span class="normal">)<a (?=href="#__codelineno-)|<a (?=id="__codelineno-)')
NOT_FOUND_RE = re.compile(r"<h1[^>]*>\s*404 - Not found\s*</h1>")


def social_tags(page: str) -> str:
    title = TITLE_RE.search(page)
    canonical = CANONICAL_RE.search(page)
    if not title or not canonical or 'property="og:title"' in page:
        return ""
    # Values come from the page's own HTML, so they are already escaped.
    name = html.escape(SITE_NAME, quote=True)
    text = title.group(1).strip().replace('"', "&quot;")
    suffix = f" - {html.escape(SITE_NAME, quote=False)}"
    text = text.removesuffix(suffix).removesuffix(f" - {name}")
    if text == "Home":
        text = name
    desc = DESC_RE.search(page)
    tags = [
        ("property", "og:type", "website"),
        ("property", "og:site_name", name),
        ("property", "og:title", text),
        ("property", "og:description", desc.group(1) if desc else ""),
        ("property", "og:url", canonical.group(1)),
        ("property", "og:image", SITE_URL + CARD),
        ("property", "og:image:width", "1200"),
        ("property", "og:image:height", "630"),
        ("property", "og:image:alt", name),
        ("name", "twitter:card", "summary_large_image"),
    ]
    return "".join(f'<meta {kind}="{key}" content="{value}">\n' for kind, key, value in tags if value)


def not_found_body() -> str:
    """404 content; reuses the category cards from the built home page."""
    home = (SITE / "index.html").read_text(encoding="utf-8")
    cards = re.findall(r'<a class="kz-card" href="([^"]+)">(.*?)</a>', home, re.DOTALL)
    if not cards:
        sys.exit("finish_site.py: no cards found on the home page, cannot build the 404 page")
    links = "\n".join(
        f'<a class="kz-card" href="{BASE_PATH}{href.removeprefix("./")}">{body}</a>' for href, body in cards
    )
    return (
        "<h1>Page not found</h1>\n"
        "<p>This page may have moved or been renamed. Search from the top of the page, "
        f'go to the <a href="{BASE_PATH}">home page</a>, or pick a section:</p>\n'
        f'<div class="kz-cards">\n{links}\n</div>'
    )


def main() -> None:
    if not (SITE / CARD).is_file():
        sys.exit(f"finish_site.py: {SITE / CARD} is missing")
    tagged = 0
    for path in SITE.rglob("*.html"):
        page = path.read_text(encoding="utf-8")
        new = LINE_LINK_RE.sub('<a tabindex="-1" ', page)
        tags = social_tags(new) if 'http-equiv="refresh"' not in new else ""
        if tags:
            new = new.replace("</head>", tags + "</head>", 1)
            tagged += 1
        if new != page:
            path.write_text(new, encoding="utf-8")

    missing = SITE / "404.html"
    page, count = NOT_FOUND_RE.subn(lambda _: not_found_body(), missing.read_text(encoding="utf-8"))
    if count != 1:
        sys.exit("finish_site.py: the theme's 404 heading was not found")
    missing.write_text(page, encoding="utf-8")
    print(f"added link previews to {tagged} pages and rebuilt the 404 page")


if __name__ == "__main__":
    main()
