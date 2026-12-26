# portfolio-site

The personal site of **Ahmed Marzouk** — AI & Data Science student at Menoufia National University, Egypt. One page, in English and Arabic, that a reader can take in quickly and understand what he builds, what it measured, and what he has to show for it.

**Live:** https://ahmedmarzouk-ai.github.io/
**Arabic:** https://ahmedmarzouk-ai.github.io/ar/

## Why it exists

A CV says "computer vision" and "Arabic NLP". This page says what that means: a rover that maps a room and drives around it with no cloud connection, twenty-two repositories each carrying a number that could embarrass it, and the certificates themselves rather than a claim that they exist.

## How it is built

Two pages generated from one template, so the English and the Arabic cannot drift apart:

```
scripts/build.py         one template, two dictionaries (en, ar) -> index.html + ar/index.html
data/projects.json       the 22 project rows: name, one line, three numbers, description, figure, repo
data/certs.json          the 5 credentials: issuer, title, date, length, credential ID, PDF or image
assets/css/site.css      all styling: black ground, gold for measurements, one electric blue
assets/js/main.js        progress hairline, scroll reveals, section marker. No dependencies.
assets/certs/            the certificate PDFs as the issuer sent them
assets/img/              photographs and per-project figures, jpg + webp
```

Rebuild after changing anything in `data/`:

```bash
python3 scripts/build.py
python3 scripts/check.py     # also runs in CI on every push
```

`check.py` fails the build if a local link does not resolve, if a page loses `lang`/`dir`, if the Arabic page is not `rtl`, or if a page has no `<picture>` element.

## What is on the page

1. **Hero** — name, one sentence, and the four headline measurements.
2. **Selected work** — a ledger of 22 repositories. Each row is a `<details>` element: the summary carries the name, what it shows and three measured numbers; opening it shows the figure, the description, the stack and the repository link. No JavaScript is needed to open one.
3. **The rover** — case study, specification, what was measured and what was not, three photographs.
4. **Credentials** — four MaharaTech certificates (the PDF the platform issued, in English and Arabic, each with its credential ID), the Faculty of Engineering's certificate of thanks for the rover, and the first-place result stated as his own account because it has no paper.
5. **About, education, speaking, leadership, stack, contact.**

## Rules the content follows

- Every project number is read from that repository's own results file. Where a result is bad, the row says so.
- Nothing is claimed that has no document behind it. The one result without a certificate says that in the sentence.
- Photographs are his own. Contact details on the exhibition poster are blurred in `assets/img/poster.jpg` before publishing.

## Run it locally

```bash
python3 -m http.server 8000     # then open http://localhost:8000/
```

## Notes

- The Arabic page is RTL throughout and uses IBM Plex Sans Arabic; the layout is mirrored with CSS logical properties, not with `left`/`right` overrides.
- Motion is limited to scroll reveals, a progress hairline and one scanning rule under the hero, and all of it is switched off under `prefers-reduced-motion`.
- There is a print stylesheet: printing gives a clean, light document.

## Licence

MIT for the code. The photographs, the certificates and the poster are Ahmed Marzouk's own and are not covered by the MIT grant — ask before reusing them.
