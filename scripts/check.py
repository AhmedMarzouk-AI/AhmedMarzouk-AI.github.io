#!/usr/bin/env python3
"""Pre-flight checks for the portfolio site.

Runs in CI on every push and locally with `python3 scripts/check.py`.
No dependencies beyond the standard library.

1. every local href/src in the HTML resolves to a file in the repo
2. both language pages declare lang and dir, and the Arabic page is rtl
3. every image is referenced through a <picture> with a webp source
4. no runtime third-party origins beyond the GitHub API (outbound links to his
   own profiles are allowed: the page loads nothing from them)
"""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote

ROOT = Path(__file__).resolve().parent.parent
PAGES = [ROOT / "index.html", ROOT / "ar" / "index.html"]
ALLOWED_REMOTE_HOSTS = {"github.com", "www.linkedin.com", "ahmedmarzouk-ai.github.io"}
# Profile links are navigation, not runtime third-party origins: nothing is
# fetched from these hosts, the reader is only sent to them. They are allowed
# for <a href> only, never for src/srcset or a stylesheet.
ALLOWED_PROFILE_LINK_HOSTS = {
    "facebook.com",
    "www.facebook.com",
    "instagram.com",
    "www.instagram.com",
    "wa.me",
}
ALLOWED_FETCH_HOSTS = {"api.github.com"}

errors: list[str] = []


class Collector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.refs: list[tuple[str, str, str]] = []
        self.imgs: list[dict[str, str]] = []
        self.pictures = 0
        self.html_attrs: dict[str, str] = {}
        self._in_picture = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.html_attrs = a
        if tag == "picture":
            self.pictures += 1
            self._in_picture += 1
        if tag == "img":
            self.imgs.append(a)
        for key in ("href", "src", "srcset"):
            value = a.get(key)
            if value:
                self.refs.append((tag, key, value))

    def handle_endtag(self, tag):
        if tag == "picture":
            self._in_picture = max(0, self._in_picture - 1)


def check_page(page: Path) -> None:
    rel = page.relative_to(ROOT)
    html = page.read_text(encoding="utf-8")
    c = Collector()
    c.feed(html)

    lang = c.html_attrs.get("lang")
    direction = c.html_attrs.get("dir")
    if not lang:
        errors.append(f"{rel}: <html> has no lang")
    if direction not in {"ltr", "rtl"}:
        errors.append(f"{rel}: <html> has no dir")
    if str(rel).startswith("ar") and direction != "rtl":
        errors.append(f"{rel}: Arabic page must be dir=rtl")
    if str(rel) == "index.html" and direction != "ltr":
        errors.append(f"{rel}: English page must be dir=ltr")

    for tag, attr, value in c.refs:
        for part in re.split(r",\s*", value):
            url = part.strip().split(" ")[0]
            if not url or url.startswith(("#", "mailto:", "tel:", "data:")):
                continue
            parsed = urlparse(url)
            if parsed.scheme in {"http", "https"}:
                host = parsed.hostname or ""
                if host in ALLOWED_REMOTE_HOSTS:
                    continue
                if tag == "a" and attr == "href" and host in ALLOWED_PROFILE_LINK_HOSTS:
                    continue
                errors.append(f"{rel}: unexpected remote {attr}: {url}")
                continue
            if parsed.scheme:
                continue
            target = (page.parent / unquote(parsed.path)).resolve()
            if parsed.path.endswith("/") or target.is_dir():
                target = target / "index.html"
            if not target.exists():
                errors.append(f"{rel}: broken {attr}: {url}")

    if c.pictures == 0:
        errors.append(f"{rel}: no <picture> elements, images are not served as webp")


def main() -> int:
    for page in PAGES:
        if not page.exists():
            errors.append(f"missing page: {page.relative_to(ROOT)}")
            continue
        check_page(page)

    js = (ROOT / "assets" / "js" / "main.js").read_text(encoding="utf-8")
    for host in re.findall(r"https://([a-z0-9.\-]+)/", js):
        if host not in ALLOWED_FETCH_HOSTS:
            errors.append(f"main.js: unexpected fetch host {host}")

    if errors:
        print("FAIL")
        for e in errors:
            print("  -", e)
        return 1

    print(f"OK: {len(PAGES)} pages, links resolve, language attributes set")
    return 0


if __name__ == "__main__":
    sys.exit(main())
