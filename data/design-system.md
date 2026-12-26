# Design system — the rebuilt page

Source: Ahmed's brief via main, 26 Dec 2026 — "black, gold and bright blue, the same palette as the project cards, something nobody has seen before." Build to this; do not improvise a second identity.

## Colour — black ground, gold for measurement, one electric blue for light only

| token | value | use |
| --- | --- | --- |
| `--bg` | `#05070B` | page base. Near-black with a trace of blue, never `#000` |
| `--bg-2` | `#070A11` | alternating sections, so the page has a rhythm without borders |
| `--surface` | `#0A0E16` | cards: credentials, chips, award panel |
| `--ink` | `#F2F0EA` | type. Warm off-white, never pure white |
| `--ink-2` | `#9AA4B6` | body copy, descriptions |
| `--ink-3` | `#66707F` | labels, captions, secondary metadata |
| `--gold` | `#E3B44B` | every measured number, section kickers, links, the active nav item |
| `--gold-2` | `#F7E0A8` | the light end of the gold gradient, hover states |
| `--blue` | `#2E6BE6` | light only: the top-right field, the progress hairline. Never a button, never text on a dark ground |
| `--blue-2` | `#7BA8FF` | focus rings, the blue end of the progress hairline |

Rules:
- Gold means "this was measured". It appears on figures, credential IDs, kickers and links, not on body copy or headings at large size. The one exception is the second line of the name in the hero.
- Blue is atmosphere and focus. It is never a surface colour and never carries meaning on its own.
- Hairlines are `rgba(242,240,234,0.09)`. Cards take a 1px hairline, no shadow, and a gold top rule that draws in on hover.
- No gradients on buttons. One gradient in the page that is not decoration: the name.

## Type
- Display: Instrument Sans, weight 700, tracking −0.05em, line-height 0.83. The name is two lines, second line in the gold gradient.
- Headings: Instrument Sans 600, tracking −0.035em, max 22ch so they break where the thought breaks.
- Labels and every figure: IBM Plex Mono, uppercase, letter-spacing 0.12–0.2em, 0.6–0.72rem.
- Arabic: IBM Plex Sans Arabic, RTL, tracking 0, line-height 1.16 on headings. Latin technical strings inside Arabic (`44.0/s`, credential IDs, repo names) are isolated LTR so they do not reverse.

## Layout
- `--maxw: 1240px`, gutters `clamp(20px, 4.2vw, 60px)`.
- Sections are separated by a hairline, not by boxes. Section padding is `clamp(64px, 7vw, 126px)` — width-based, so a tall window does not stretch the page.
- The work section is a ledger, not a card grid: numbered rows, numbers right-aligned in mono, one row opening at a time via `<details>`.

## Motion
- Scroll reveals: 16px rise, 700ms, `cubic-bezier(.16,1,.3,1)`, 70ms stagger via `--i`.
- One scanning rule under the hero, 9s loop, and a 1px progress hairline in the header.
- Everything is inside a `prefers-reduced-motion` guard, and nothing blocks reading or shifts layout.

## Page order
Hero (portrait plate, name, thesis, four readouts) → Work ledger (22 rows) → Rover case study → Credentials (4 PDF cards, the faculty certificate, the award as his own account, completions) → About + facts → Education → Speaking + Leadership → Stack → Contact + QR.

## Content rules
- Every number comes from its repository's results file. Nothing from memory.
- Every credential links the document the issuer sent. Where there is no document, the page says so in the sentence.
- No stock imagery, no invented handles, no logos he has not earned.
- Print: white paper, black type, no nav, no figures, no QR. The ledger prints as a list of names, numbers and one-line descriptions.
