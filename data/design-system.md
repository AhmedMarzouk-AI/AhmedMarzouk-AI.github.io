# Design system — agreed direction

Source: Ahmed's brief via main, 24 Dec 2026. Build to this, do not improvise a second identity.

## Colour — four, and the black stays dominant

| token | value | use |
| --- | --- | --- |
| `--bg` | `#0B0E14` | page base, a near-black with blue in it, never pure black |
| `--surface` | `#12161F` | raised cards, the one step up from the base |
| `--ink` | `#E8E6E1` | type, warm off-white, never pure white |
| `--ink-2` | `#9AA3B2` | secondary type, captions, labels |
| `--violet` | `#7C5CFF` | cool end of the identity gradient |
| `--azure` | `#4A7DFF` | middle of the identity gradient |
| `--apricot` | `#FFB37B` | the rare warm note: numbers, active state, one rule |
| `--teal` | `#2E6F6A` | optional fourth, sits between violet and apricot |

Rules:
- The violet/azure/apricot trio appears as one soft gradient, large and blurred, at low opacity, behind the hero and in at most two other glows on the whole page.
- Headlines may take the gradient. Body text never does.
- Apricot is the only colour on data: the project numbers, the active nav item, one hairline. Not on every card.
- No gradient buttons, no rainbow borders, no colour on every card. Big colour fields, generous black space, small sharp type on top.
- Hairlines: `rgba(232,230,225,0.10)`. Cards: surface, 1px hairline, no glow unless hovered.

## Type
- Display: the existing tight grotesque (Instrument Sans), negative tracking at large sizes.
- Labels and figures: IBM Plex Mono, uppercase, wide tracking.
- Arabic: IBM Plex Sans Arabic, RTL, Latin technical strings in `<bdi>`.

## Motion
- Slow, long easing (600–900ms, `cubic-bezier(.16,1,.3,1)`), large soft movement. Nothing bouncy.
- Scroll reveals with a small stagger; hero parallax at low amplitude; numbers count up once when they enter the viewport.
- All of it inside `@media (prefers-reduced-motion: no-preference)`, and nothing that blocks reading or shifts layout.

## Page order
Hero (photo + gradient field) → Projects (cards, strongest first, numbers animated) → Rover case study → Education, credentials, award → Speaking (photos) → Leadership → Skills → Earlier work → About (portrait) → Contact (links row with icons + QR).

## Content rules
- Every number comes from its repo README or a committed metrics file. Nothing from memory.
- Project cards: name, "what it shows" in one line, three numbers, stack, repo link, one visual. Visual is the repo's own committed figure; if there is none, generate one from the committed metrics and caption what it plots.
- Accounts row: only verified accounts (GitHub, LinkedIn, email, this site). No invented handles, no stock imagery, no fake logos.
- Keep the print stylesheet working through the redesign.

## Craft standard (raised by Ahmed, 24 Dec 2026: "very professional")

Reference class: Linear, Vercel, Rauno Freiberg, Emil Kowalski, Family. Restraint, precision, one strong idea.

### Type scale — one ratio, 1.25, base 16px
| step | size | use |
| --- | --- | --- |
| display | clamp(2.75rem, 7vw, 5.5rem) | hero name only, letter-spacing -0.04em, line-height 0.95 |
| h1 | clamp(2rem, 4.5vw, 3.25rem) | section headlines, letter-spacing -0.03em, line-height 1.02 |
| h2 | 1.75rem | card titles, line-height 1.15 |
| h3 | 1.25rem | subheads |
| body | 1.0625rem | line-height 1.6, measure 62-68ch |
| small | 0.9375rem | captions, line-height 1.5 |
| label | 0.6875rem | mono, uppercase, tracking 0.12em |

Headlines get an explicit measure so they never wrap badly. Body never exceeds 68ch.

### Spacing — 4px grid
4, 8, 12, 16, 24, 32, 48, 64, 96, 128. Section rhythm: 96-128px desktop, 64px phone. No arbitrary values anywhere.

### Alignment
- Headlines flush to the same left edge as body copy (one container, one gutter).
- Numbers right-aligned in their column, or aligned on the decimal; never centred.
- Grids sized so the last row is never a single orphan card: 8 cards in a 2-up grid is 4 rows; if a 9th lands, it spans full width as a wide card.

### Images
- One aspect ratio per context: hero 4:5, project figures 16:10, portraits 4:5, gallery 4:3.
- Corner radius 2px (sharp, editorial) on all images; 1px hairline `rgba(232,230,225,0.10)`; inner shadow `inset 0 0 0 1px rgba(11,14,20,0.6)` so they sit on the dark base.
- No drop shadows on photos. Consistent treatment across all 12.

### Micro-interactions
- Link underline grows from left (RTL: from right) over 220ms.
- Card hover: translateY(-2px), shadow `0 18px 40px rgba(0,0,0,0.45)`, border lightens one step.
- Focus ring: 2px `--apricot` at 60%, 2px offset, visible on keyboard only.
- Hover states change colour and border, not opacity.

### Motion and one idea
- One idea, executed well: the colour field drifts as you scroll (transform only, no layout), and the project numbers count up once when they enter view. Everything else is a quiet reveal.
- Long ease `cubic-bezier(.16,1,.3,1)`, 600-900ms. Nothing bouncy. All inside `prefers-reduced-motion: no-preference`.

### Details that separate professional from template
- Favicon and social card regenerated in the new palette (SVG favicon, 1200x630 OG image per language).
- Per-language `<title>` and meta description, canonical, hreflang, OG/Twitter tags.
- A real 404 page in the same design, linking home and to the Arabic version.
- A designed footer: name, one line, links row with icons, language switch, the year, and the build note.
- Print stylesheet kept working after the redesign.
