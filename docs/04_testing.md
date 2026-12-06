# Testing, security and quality

## Automated checks
**Test runner** `tools/run_tests.py` (Python, Playwright, Chromium) runs 25 tests and writes `docs/tests.csv`. Run on `http://localhost:8765/` (static files from `src/`): **25 / 25 passed**. T-15 (AC-14, no placeholder text) passes now that the author has supplied the seven personal facts. T-22 to T-25 were added after the independent review (see `05_ai_review.md`).

**Accessibility scan** `tools/axe_check.py` with axe-core 4.10.2 (rules wcag2a, wcag2aa, wcag21aa, best-practice) on 12 combinations (kk, ru, en x light, dark x 1280 px, 375 px): 0 violations (`docs/evidence/axe_report.txt`, re-run after the last code change).

**Traceability** Every acceptance criterion AC-01..AC-14 appears in `docs/tests.csv`; the table AC to tests:

| AC | Tests | AC | Tests |
| --- | --- | --- | --- |
| AC-01 | T-01, T-16, T-17, T-25 | AC-08 | T-09 |
| AC-02 | T-02, T-04 | AC-09 | T-10, T-20, T-22 |
| AC-03 | T-03 | AC-10 | T-11 |
| AC-04 | T-05, T-24 | AC-11 | T-12 |
| AC-05 | T-06 | AC-12 | T-13 |
| AC-06 | T-07, T-19 | AC-13 | T-14, T-23 |
| AC-07 | T-08 | AC-14 | T-15 |

Extra tests without AC: T-18 (performance: 28.0 KB, load event 27 ms locally), T-21 (JavaScript disabled).

## Manual user testing
Recorded from the author's log (checkpoint 04, 2026-12-06). Tester: A.O., a groupmate (initials only, no consent to publish the full name was recorded). Device: mobile screen size (the exact device is not in the log). Scenarios: language switch KK / RU / EN on the mobile layout, reload after choosing Kazakh and Russian, external links. Result: the chosen language was kept after reload, external links open with `rel="noopener noreferrer"`; no defect reported. LIMITATION: no test on a laptop by another person and no test of the hosted URL by another person is recorded; the author should add them if they happen.

## Defects and corrections
| ID | Defect | How found | Fix | Evidence |
| --- | --- | --- | --- | --- |
| B-1 | The accessible name of the logo link stayed "Home" in Russian and Kazakh | Review probe of all `aria-label` values | `data-i18n-attr` added; test T-20 | `evidence/review_probe_before.txt`, `review_probe_after.txt` |
| B-2 | Visitors without JavaScript saw no hint about the language buttons | Review of the no-script case | `noscript` notice; test T-21 | T-21 |
| B-3 | Seven author fields were still marked | Test T-15 | Closed: the author supplied the facts | T-15 PASS |
| B-4 | After the content update `content.js` exported `window.CONTENT` (app and tests expect `window.I18N`) and lost the keys `meta.title`, `meta.desc`: language switching did nothing, 10 of 21 tests passed | Full run of the suite | Renamed to `window.I18N`, restored the two keys in kk, ru, en | `ai/exchange-04.md`, T-01..T-21 |
| B-5 | Defects R-07 to R-15 of the independent review (invalid `?lang`, Russian word in Kazakh text, brand link label, open menu in landscape, title mismatch, CSP `data:`) | Independent review (`05_ai_review.md`) | Fixed in `src/`; tests T-22 to T-25 | `ai/exchange-06.md` |

## HTTPS, input validation, secrets, authentication, failure handling, backup
**HTTPS** Local tests ran on http://localhost only. The site is published by GitHub Pages, which serves it over HTTPS. The deployed test run is PENDING (author), because the assistant's sandbox cannot reach the site (see 06_deployment.md). All external links in the code already use https (T-08, T-09).
**Input validation** The site has no form and no free-text input. The only external input is `?lang=`; it is checked against a fixed list and anything else becomes `en` (T-14). The value is never written into the page as HTML.
**Secrets** None in the code. Public repository: the author must check the Git history before publishing (`git log -p | grep -i -E "password|token|key"`).
**Authentication** None (`has_auth=false`); there is no private area.
**Failure handling** Blocked localStorage, invalid `?lang`, JavaScript disabled (T-14, T-21).
**Content Security Policy** A `meta` CSP (`default-src 'self'`, no inline script or style). LIMITATION: a `meta` CSP cannot set `frame-ancestors`; GitHub Pages does not let the owner set response headers, so `frame-ancestors`, HSTS and `X-Content-Type-Options` cannot be added; this is accepted for a static personal page.
**Backup** The source is in Git (and a copy of the repository ZIP is kept by the author). GitHub holds the repository and serves the site from it.
