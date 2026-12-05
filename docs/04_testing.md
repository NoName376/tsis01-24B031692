# Testing, security and quality

## Automated checks
**Test runner** `tools/run_tests.py` (Python, Playwright, Chromium) runs 21 tests and writes `docs/tests.csv`. Run on `http://localhost:8765/` (static files from `src/`): **20 / 21 passed, 1 failed**. The failed test is T-15 (AC-14): the site still contains 7 "to be added" fields that only the author can fill. It is left failing on purpose; it must pass before v1.0.

**Accessibility scan** `tools/axe_check.py` with axe-core 4.10.2 (rules wcag2a, wcag2aa, wcag21aa, best-practice) on 12 combinations (kk, ru, en x light, dark x 1280 px, 375 px): 0 violations (`docs/evidence/axe_report.txt`).

**Traceability** Every acceptance criterion AC-01..AC-14 appears in `docs/tests.csv`; the table AC to tests:

| AC | Tests | AC | Tests |
| --- | --- | --- | --- |
| AC-01 | T-01, T-16, T-17 | AC-08 | T-09 |
| AC-02 | T-02, T-04 | AC-09 | T-10, T-20 |
| AC-03 | T-03 | AC-10 | T-11 |
| AC-04 | T-05 | AC-11 | T-12 |
| AC-05 | T-06 | AC-12 | T-13 |
| AC-06 | T-07, T-19 | AC-13 | T-14 |
| AC-07 | T-08 | AC-14 | T-15 (FAIL) |

Extra tests without AC: T-18 (performance: 20.8 KB, load event 48 ms locally), T-21 (JavaScript disabled).

## Manual user testing
PENDING (author). Not done yet: at least one other person must open the deployed site on a phone and a laptop in all three languages. Record their name or initials, device, date, findings and fixes here. No result is claimed.

## Defects and corrections
| ID | Defect | How found | Fix | Evidence |
| --- | --- | --- | --- | --- |
| B-1 | The accessible name of the logo link stayed "Home" in Russian and Kazakh | Review probe of all `aria-label` values | `data-i18n-attr` added; test T-20 | `evidence/review_probe_before.txt`, `review_probe_after.txt` |
| B-2 | Visitors without JavaScript saw no hint about the language buttons | Review of the no-script case | `noscript` notice; test T-21 | T-21 |
| B-3 | Seven author fields are still marked | Test T-15 | Open: the author fills them | T-15 FAIL |

## HTTPS, input validation, secrets, authentication, failure handling, backup
**HTTPS** Local tests ran on http://localhost only. The hosted site must be checked over HTTPS after upload (PENDING, see 06_deployment.md). All external links in the code already use https (T-08, T-09).
**Input validation** The site has no form and no free-text input. The only external input is `?lang=`; it is checked against a fixed list and anything else becomes `en` (T-14). The value is never written into the page as HTML.
**Secrets** None in the code. Public repository: the author must check the Git history before publishing (`git log -p | grep -i -E "password|token|key"`).
**Authentication** None (`has_auth=false`); there is no private area.
**Failure handling** Blocked localStorage, invalid `?lang`, JavaScript disabled (T-14, T-21).
**Content Security Policy** A `meta` CSP (`default-src 'self'`, no inline script or style). LIMITATION: a `meta` CSP cannot set `frame-ancestors`; InfinityFree does not let free accounts set arbitrary response headers (to be confirmed by the author on the hosted site).
**Backup** The source is in Git (and a copy of the repository ZIP is kept by the author). InfinityFree holds only a copy of `src/`.
