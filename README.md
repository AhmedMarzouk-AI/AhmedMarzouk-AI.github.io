# portfolio-site

The personal site of **Ahmed Marzouk** — AI & Data Science student at Menoufia National University, Egypt. One page, in English and Arabic, that a recruiter can read in two minutes and understand what he builds and what he has actually finished.

**Live:** https://ahmedmarzouk-ai.github.io/portfolio-site/
**Arabic:** https://ahmedmarzouk-ai.github.io/portfolio-site/ar/

## Why it exists

A CV says "computer vision" and "Arabic NLP". This says what that means: a rover that maps a room and drives around it with no cloud connection, and a list of what is being built next, with honest statuses. Every claim on the page is either a thing that was demonstrated or is labelled as not yet done.

## What is in it

- **Hand-written HTML, one stylesheet, one small script.** No framework, no build step, no external requests at runtime. Fonts are self-hosted (`assets/fonts/`), so the page renders the same offline.
- **Two authored language versions.** `index.html` (English, `dir="ltr"`) and `ar/index.html` (Arabic, `dir="rtl"`). The Arabic is written as Arabic, not machine-translated from the English, and the layout is mirrored with CSS logical properties rather than patched with `left`/`right` overrides.
- **Light and dark.** Follows the system theme, with a manual switch that is remembered in `localStorage`. The theme is applied before first paint, so there is no flash.
- **One live number.** The repository count and last-push date in the header are fetched from the public GitHub API at load time (`assets/js/main.js`), with a static fallback if the request fails. Nothing else on the page is dynamic.
- **Real photographs.** The rover section uses the exhibition photographs and the poster. Contact details on the poster (a phone number and student IDs) are blurred in `assets/img/poster.jpg` before publishing.

## Structure

```
index.html               English page
ar/index.html            Arabic page (RTL)
assets/css/main.css      all styles, light + dark, LTR + RTL
assets/js/main.js        theme switch and the live GitHub stat
assets/fonts/            Instrument Sans, IBM Plex Mono, IBM Plex Sans Arabic (woff2)
assets/img/              photographs and the poster, jpg + webp
favicon.svg
.nojekyll                tells GitHub Pages to serve files as they are
```

## Run it locally

No toolchain needed:

```bash
python3 -m http.server 8000
# then open http://localhost:8000/
```

Or open `index.html` directly in a browser. The GitHub stat will not load from `file://` (CORS), which is why the static fallback text exists.

## Editing it

- **Add a project:** copy one `.index__row` block in both `index.html` and `ar/index.html`, and set the status class — `.status` (shipped), `.status--now` (building), `.status--next` (planned). Keep the two pages in step; they are not generated from one source on purpose, because the Arabic reads better written than converted.
- **Change a colour or space:** every value is a custom property at the top of `main.css`. Dark mode overrides only the tokens, never the layout.
- **Add a photograph:** export a `.webp` and a `.jpg` at the same dimensions, drop them in `assets/img/`, and reference both in a `<picture>` element so the webp is preferred.

## Limits worth knowing

- The Arabic page and the English page are maintained by hand, so they can drift apart if only one is edited.
- The GitHub stat is unauthenticated, so it is rate-limited (60 requests per hour per IP). It fails silently to the static text.
- The rover's bench numbers (avoidance success rate, path efficiency, control-loop jitter) are not measured yet. The page says so instead of quoting the poster's target figure.

## Licence

MIT for the code. The photographs and the poster are Ahmed Marzouk's own and are not covered by the MIT grant — ask before reusing them.
