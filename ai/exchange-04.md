---
id: 4
date: 2026-12-06
tool: Claude Code session on claude.ai (free plan)
model: Claude Sonnet 5.5
stage: debugging
status: real
---
## Prompt summary
Debug why `tools/run_tests.py` fails 11 of 21 tests after the content update (`T-01`, `T-14`, `T-16`), and fix the root cause.

## Exact prompt
> `python3 tools/run_tests.py http://localhost:8765/` now fails (only 10 of 21 pass), with errors like `Cannot read properties of undefined (reading 'en')` and `Expecting value: line 1 column 1`.
>
> Repository map: `src/js/content.js`, `src/js/app.js`, `src/index.html`, `tools/run_tests.py`, `docs/tests.csv`.
>
> Requirements: restore the `window.I18N` contract expected by `app.js` and `tools/run_tests.py`, ensure `meta.title` and `meta.desc` exist in all 3 languages (kk, ru, en), and re-run the full suite to confirm 21/21 pass.

## Complete response
Running `python3 tools/run_tests.py http://localhost:8765/` gave 10 of 21 passed. Output (extract): `T-01 FAIL - html lang=en; education heading="Education"`, `T-14 FAIL - page errors=["Cannot read properties of undefined (reading 'en')", ...]`, `T-16 FAIL - error: Expecting value: line 1 column 1`. Cause (verified): `src/js/content.js` assigned `window.CONTENT`, while `app.js` and the tests read `window.I18N`, and the dictionaries had no `meta.title` and `meta.desc` that `app.js` needs. Fix: `window.I18N = {`, and the two keys added to kk, ru, en (the old titles are in `docs/tests.csv` of the first build). After the fix: 21 of 21 pass. Regression: the whole suite (T-01 to T-21) already covers it.

## Output used
The fix as described.

## Problems found
A content update done outside this repository's workflow broke the code contract between files; nothing ran the tests after the update.

## Changes made
`src/js/content.js` (variable name and two keys per language).

## Verification sources
Terminal outputs before and after the fix; `docs/tests.csv`; `docs/04_testing.md` defect B-4.
