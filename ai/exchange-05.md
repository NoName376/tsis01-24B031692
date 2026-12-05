---
id: 5
date: 2026-12-06
tool: Claude Code session on claude.ai (free plan)
model: Claude Sonnet 5.5
stage: refactoring
status: real
---
## Prompt summary
Refactor `src/js/app.js` into small, named helper functions for readability without changing its behaviour.

## Exact prompt
> Refactor `src/js/app.js` into small, single-purpose helper functions without changing any runtime behaviour or breaking `AC-01..AC-14`.
>
> Repository map: `src/js/app.js`, `src/js/content.js` (`window.I18N`), `src/index.html`, `tools/run_tests.py`, `tools/axe_check.py`.
>
> Constraints: keep `'use strict'`, no external dependencies, preserve CSP compliance and all DOM/ARIA behaviour, then verify with `run_tests.py` (25/25) and `axe_check.py` (0 violations).

## Complete response
`src/js/app.js` was split into named steps: `each` helper, `fromStorage`, `saveToStorage`, `fromQuery`, `fromBrowser`, `translateText`, `translateAttributes`, `markActiveButton`, `updateAddressBar`, `initMenu` with one `setOpen` function. Behaviour is the same, apart from the two review fixes already made in exchange 02. Before: the old file is a single function with three event blocks; after: 143 diff lines. Verification: 25 of 25 tests pass and axe reports 0 violations after the refactor.

## Output used
The whole new `src/js/app.js`.

## Problems found
1. `apply(code)` in `src/js/app.js` reads `window.I18N[code]` without checking `if (!window.I18N)` first; if `content.js` fails to load, `apply` throws a `TypeError`.
2. `initMenu()` does not close `.nav.open` when the viewport is resized back to desktop width (also noted in R-07).
3. `run_tests.py` and `axe_check.py` only verify runtime behaviour and accessibility, not code readability, so the refactoring had to be checked by manual review.

## Changes made
`src/js/app.js` only.

## Verification sources
`python3 tools/run_tests.py http://localhost:8765/` (25 of 25), `python3 tools/axe_check.py` (0 violations, `docs/evidence/axe_report.txt`).
