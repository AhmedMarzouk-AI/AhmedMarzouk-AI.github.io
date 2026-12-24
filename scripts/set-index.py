#!/usr/bin/env python3
"""Rewrite the project index rows in both languages in one pass.

Each row in index.html and ar/index.html carries data-project="<slug>".
This script sets, per row, the status label and whether the project name
links to its own repository or stays plain text.

Usage:
    python3 scripts/set-index.py --set egyptian-plate-ocr=shipped:egyptian-plate-ocr
    python3 scripts/set-index.py --set arabic-dialect-id=shipped --set arabic-doc-intake-platform=planned

--set takes slug=status[:repo]. status is one of shipped, building, planned.
repo is the repository name under the user's GitHub account, and is only
meaningful for shipped rows. Without a repo the name is plain text.
Run with --dry-run to see the changes without writing.
"""

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = {
    "en": ROOT / "index.html",
    "ar": ROOT / "ar" / "index.html",
}

LABELS = {
    "en": {"shipped": ("Shipped", ""), "building": ("Building", " status--now"), "planned": ("Planned", " status--next")},
    "ar": {"shipped": ("مكتمل", ""), "building": ("قيد البناء", " status--now"), "planned": ("مخطّط", " status--next")},
}

GH = "https://github.com/AhmedMarzouk-AI"

ROW = '<div class="index__row" data-project="%s">'
NAME_RE = re.compile(r'(<div class="index__name">)(.*?)(</div>)')
STATUS_RE = re.compile(r'<div class="status( status--[a-z]+)?"><i aria-hidden="true"></i>(.*?)</div>')


def parse_sets(values):
    sets = {}
    for v in values:
        try:
            slug, rest = v.split("=", 1)
        except ValueError:
            sys.exit("bad --set %r, expected slug=status[:repo]" % v)
        if ":" in rest:
            status, repo = rest.split(":", 1)
        else:
            status, repo = rest, ""
        status = status.strip()
        repo = repo.strip().strip("/")
        if status not in LABELS["en"]:
            sys.exit("bad status %r for %s (use shipped, building or planned)" % (status, slug))
        if status == "shipped" and not repo:
            sys.exit("shipped row %s needs a repo name (slug=shipped:repo-name)" % slug)
        if status != "shipped" and repo:
            sys.exit("only shipped rows take a repo name (%s)" % slug)
        sets[slug.strip()] = (status, repo)
    return sets


def rewrite(html, lang, sets, dry):
    parts = html.split('<div class="index__row"')
    head, chunks = parts[0], parts[1:]
    seen = set()
    out = [head]
    for chunk in chunks:
        m = re.match(r' data-project="([^"]+)">', chunk)
        if not m:
            out.append('<div class="index__row"' + chunk)
            continue
        slug = m.group(1)
        body = chunk[m.end():]
        if slug in sets:
            status, repo = sets[slug]
            label, cls = LABELS[lang][status]
            name_html = '<a href="%s/%s">%s</a>' % (GH, repo, slug) if repo else slug
            body, n1 = NAME_RE.subn(lambda _m: _m.group(1) + name_html + _m.group(3), body, count=1)
            body, n2 = STATUS_RE.subn(
                '<div class="status%s"><i aria-hidden="true"></i>%s</div>' % (cls, label), body, count=1
            )
            if not (n1 and n2):
                sys.exit("could not rewrite row %s in %s (name=%d status=%d)" % (slug, lang, n1, n2))
            seen.add(slug)
            print("  %-4s %-30s -> %-8s %s" % (lang, slug, status, (GH + "/" + repo) if repo else "(plain text)"))
        out.append(ROW % slug + body)
    missing = set(sets) - seen
    if missing:
        sys.exit("rows not found in %s: %s" % (lang, ", ".join(sorted(missing))))
    return "".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", action="append", default=[], metavar="SLUG=STATUS[:REPO]")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    if not args.set:
        ap.error("give at least one --set slug=status[:repo]")
    sets = parse_sets(args.set)
    for lang, path in FILES.items():
        html = path.read_text(encoding="utf-8")
        new = rewrite(html, lang, sets, args.dry_run)
        if new == html:
            print("  %-4s no change" % lang)
            continue
        if not args.dry_run:
            path.write_text(new, encoding="utf-8")
        print("  %-4s %s" % (lang, "would write" if args.dry_run else "written"))
    print("done" if not args.dry_run else "dry run, nothing written")


if __name__ == "__main__":
    main()
