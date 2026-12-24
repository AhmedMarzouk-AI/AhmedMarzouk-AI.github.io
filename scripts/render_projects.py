#!/usr/bin/env python3
"""Render the projects section into both pages from data/projects.json.

One entry per repo. Adding a repo is one JSON entry and one run of this script;
nothing is hand-placed in the HTML.

    python3 scripts/render_projects.py            # write both pages
    python3 scripts/render_projects.py --check     # exit 1 if the pages are stale

The section is injected between the markers below, which must exist in each page:

    <!-- projects:start -->
    ...
    <!-- projects:end -->
"""

import argparse
import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "projects.json"
PAGES = {"en": ROOT / "index.html", "ar": ROOT / "ar" / "index.html"}
START = "<!-- projects:start -->"
END = "<!-- projects:end -->"
GH = "https://github.com/AhmedMarzouk-AI"


def esc(text):
    return html.escape(text, quote=False)


def card(entry, lang):
    e = esc
    slug = entry["slug"]
    numbers = "".join(
        f'<div class="pcard__num{" pcard__num--lead" if i == 0 else ""}">'
        f'<b>{e(n["v"])}</b>'
        f'<span>{e(n["k"][lang])}</span></div>'
        for i, n in enumerate(entry["numbers"])
    )
    if entry.get("image"):
        media = (
            f'<figure class="pcard__media">'
            f'<picture>'
            f'<source srcset="{{pre}}assets/img/{entry["image"].rsplit(".", 1)[0]}.webp" type="image/webp">'
            f'<img src="{{pre}}assets/img/{entry["image"]}" width="900" height="500" '
            f'alt="{e(entry.get("image_alt", {}).get(lang, ""))}" loading="lazy" decoding="async">'
            f"</picture>"
            f'<figcaption>{e(entry.get("caption", {}).get(lang, ""))}</figcaption>'
            f"</figure>"
        )
    else:
        media = ""
    return f'''
      <article class="pcard{' pcard--wide' if not entry.get("image") else ''}">
        {media}
        <div class="pcard__body">
          <h3 class="pcard__name"><a href="{GH}/{entry["repo"]}" rel="me">{e(entry["name"])}</a></h3>
          <p class="pcard__shows">{e(entry["shows"][lang])}</p>
          <p class="pcard__desc">{e(entry["desc"][lang])}</p>
          <div class="pcard__nums">{numbers}</div>
          <p class="pcard__foot"><span>{e(entry["stack"])}</span><a class="pcard__link" href="{GH}/{entry["repo"]}">{'Repository' if lang == 'en' else 'المستودع'} &#8599;</a></p>
        </div>
      </article>'''


def section(entries, lang):
    pre = "" if lang == "en" else "../"
    head = "Projects, with their numbers" if lang == "en" else "المشاريع، بأرقامها"
    note = (
        "The public repositories worth reading, each with its own numbers and its own output. The figures come from each repository, not from a résumé. The rover has its own section further down."
        if lang == "en"
        else "المستودعات العامة التي تستحق القراءة، لكل منها أرقامها ومخرجاتها. الأرقام من كل مستودع نفسه، لا من سيرة ذاتية. وللروفر قسمه الخاص أسفل الصفحة."
    )
    cards = "".join(card(e_, lang).replace("{pre}", pre) for e_ in entries)
    return f'''{START}
  <section class="wrap section" id="projects">
    <div class="section__head">
      <span class="num">01</span>
      <h2>{head}</h2>
    </div>
    <p class="section__note">{note}</p>
    <div class="pgrid">{cards}
    </div>
  </section>
  {END}'''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    entries = sorted(json.loads(DATA.read_text(encoding="utf-8")), key=lambda x: x["order"])
    stale = False
    for lang, path in PAGES.items():
        s = path.read_text(encoding="utf-8")
        if START not in s or END not in s:
            sys.exit(f"{path}: markers missing, add {START} and {END} around the projects section")
        i = s.index(START)
        j = s.index(END) + len(END)
        new = s[:i] + section(entries, lang) + s[j:]
        if new != s:
            stale = True
            if not args.check:
                path.write_text(new, encoding="utf-8")
    print(("stale: run without --check" if stale else "up to date") if args.check else f"rendered {len(entries)} projects into both pages")
    if args.check and stale:
        sys.exit(1)


if __name__ == "__main__":
    main()
