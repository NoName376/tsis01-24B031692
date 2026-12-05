---
id: 2
date: 2026-12-05
tool: Claude Code session on claude.ai (free plan)
model: Claude Sonnet 5.5
stage: implementation
status: real
---
## Prompt summary
Apply the review findings (R-07 to R-15) to `src/` and update the trilingual dictionaries with the author's verified facts.

## Exact prompt
> Apply the review findings R-07..R-15 in `src/` and update `src/js/content.js` with my verified personal facts (school, major, interests, achievements, plans).
>
> Repository map:
> - `src/index.html` (CSP meta, `<title>`, brand link `aria-label`)
> - `src/css/style.css` (`.nav.open` mobile viewport scroll)
> - `src/js/app.js` (AC-13 invalid `?lang` fallback to `en`, Escape focus return to `.menu-btn`)
> - `src/js/content.js` (`window.I18N` kk/ru/en, identical keys, `brand.label`, Kazakh/Russian wording fixes)
>
> Constraints: keep CSP `default-src 'self'` (drop `data:` from `img-src`), keep all 3 dictionaries in parity, preserve `AGENTS.md` rules.

## Complete response
After the independent review the assistant changed: `src/js/app.js` (an invalid `?lang` now gives English; Escape returns focus to the menu button), `src/css/style.css` (`.nav.open` gets `max-height` and `overflow-y`), `src/index.html` (title equal to the English dictionary title; `img-src 'self'` without `data:`; brand link `aria-label` from the new key `brand.label`), `src/js/content.js` (new key `brand.label` in three languages; "сквозной" replaced; "объектіге бағытталған"; "Мектеп және мамандық"; "региональные этапы ICPC"). Each change was run against the suite afterwards. Not changed: the author's facts; "KBTU Open" spelling.

## Output used
All changes listed above (findings R-07 to R-15 in `docs/05_ai_review.md`).

## Problems found
The reviewer's finding on Kazakh wording (R-09) is a language judgement without a command to prove it; the author should read the Kazakh text.

## Changes made
See above. Suite after the changes: 25 of 25 pass; axe: 0 violations.

## Verification sources
`tools/run_tests.py` (`docs/tests.csv`), `tools/axe_check.py` (`docs/evidence/axe_report.txt`).
