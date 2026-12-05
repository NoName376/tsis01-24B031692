---
id: 3
date: 2026-12-05
tool: Claude Code session on claude.ai (free plan)
model: Claude Sonnet 5.5
stage: testing
status: real
---
## Prompt summary
Extend the Playwright test suite in `tools/run_tests.py` to cover the review fixes (T-22 to T-25) and regenerate `docs/tests.csv`.

## Exact prompt
> Extend `tools/run_tests.py` and `docs/tests.csv` to cover the new review fixes:
> - T-22: brand link accessible name contains visible text in kk, ru, en (WCAG 2.5.3)
> - T-23: invalid `?lang=xx` in a Russian browser falls back to English (AC-13)
> - T-24: open mobile menu fits within 667x320 and 375x667 viewports without clipping
> - T-25: no Russian-only words or letters left in the Kazakh dictionary (`src/js/content.js`)
> - Update T-20 for the new `brand.label` key.
>
> Repository map: `tools/run_tests.py`, `tools/axe_check.py`, `docs/tests.csv`, `src/index.html`, `src/js/content.js`, `src/js/app.js`.
> Run `python3 tools/run_tests.py http://localhost:8765/` and verify all 25 tests pass.

## Complete response
The assistant added four tests to `tools/run_tests.py`: T-22 (brand link accessible name contains the visible text, in kk, ru, en), T-23 (`?lang=xx` in a Russian browser gives English), T-24 (open menu fits the viewport at 667x320 and 375x667), T-25 (no Russian-only words or letters in the Kazakh dictionary). It also changed T-20 to accept the new brand label. First run of the new tests: T-25 failed twice because the pattern was too wide (Kazakh uses "ы" and "объект"); the pattern was narrowed and the run repeated. Result: 25 of 25 pass.

## Output used
T-22 to T-25 and the changed T-20.

## Problems found
The first version of T-25 flagged correct Kazakh letters (a false positive). A language test by pattern is weak: it finds known Russian-only words, not all language errors.

## Changes made
`tools/run_tests.py`; `docs/tests.csv` regenerated.

## Verification sources
Terminal output of `python3 tools/run_tests.py http://localhost:8765/`, `docs/tests.csv`.
