# AI workflow and agentic review

## Context given to the agent
Requirements (`docs/requirements.csv`), file map (6 files in `src/`), constraints (no external resources, HTTPS only, public repository), the automated-check markers from the submission guide, and the output of `tools/run_tests.py` and `tools/axe_check.py`. The agent was asked to look for correctness, accessibility, security and maintainability problems and to label each finding as verified or hypothesis.

**Independent review (R-07 and later).** A second review was run on 2026-12-06 by a fresh agent that did not see the work that produced the code. It got the exact prompt and context pack saved in `ai/exchange-06.md`, was told not to edit files, and had to label each finding verified (command run) or hypothesis. **LIMITATION:** it is the same model family (Claude), so it is independent in context, not in model. The first review (R-01 to R-06) was done by the same assistant that wrote the code and is not independent. I checked each finding below against the code before deciding.

## Review findings
| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Translate the logo link `aria-label` ("Home" stayed English in ru and kk) | accepted | Verified by probe: labels were `['Home', 'Язык', 'Основная навигация']` in RU. Screen-reader users would hear English | `docs/evidence/review_probe_before.txt`, `review_probe_after.txt`, `src/index.html`, T-20 |
| R-02 | Run an automated accessibility scan (axe-core) in 3 languages, 2 colour schemes, 2 widths | accepted | Cheap and objective; 0 violations found | `docs/evidence/axe_report.txt`, `tools/axe_check.py` |
| R-03 | Add a `noscript` notice because the language switch needs JavaScript | accepted | Without JavaScript only English is shown and a visitor would not know why | `src/index.html`, T-21 |
| R-04 | Give the monogram `alt=""` because it sits next to the name (decorative) | corrected | The submission guide requires alt text on every image and the automated check may fail an empty alt. Kept a non-empty alt and made it translated through `data-i18n-attr` | `docs/evidence/alt_probe.txt`, T-10 |
| R-05 | Raise text contrast with a stronger muted colour or a high-contrast theme | rejected | axe `color-contrast` found 0 violations in light and dark at both widths; the change would add code without evidence of a problem | `docs/evidence/axe_report.txt` |
| R-06 | Load a CSS framework and web fonts from a CDN for a "more polished" look | rejected | The assignment allows frameworks, but they would add external requests, break the CSP `default-src 'self'` and the 150 KB budget (NFR-06), and add a privacy question. The 20.8 KB page already passes layout tests | `src/index.html` (CSP), T-18 |
| R-07 | Invalid `?lang` falls back to the browser language, not to English as AC-13 says (reviewer R-01, verified) | accepted | Reproduced with a ru-RU browser: `?lang=xx` gave `ru` | `src/js/app.js` `fromQuery`, T-23 |
| R-08 | Russian word "сквозной" inside the Kazakh text (reviewer R-02, verified) | accepted | Real language error; replaced with "end-to-end" | `src/js/content.js`, T-25 |
| R-09 | Kazakh wording: hyphenated "объектіге-бағытталған"; label "Факультет" while the value says "мектеп" (reviewer R-03, hypothesis from language judgement) | accepted | Low risk, small change; the author should still read the Kazakh text | `src/js/content.js` |
| R-10 | Russian "отборочные этапы ICPC" changes the meaning of "regional contests"; "KBTU Open" written in Latin (reviewer R-04) | corrected | Changed to "региональные этапы ICPC"; "KBTU Open" left as the author wrote it (event name) | `src/js/content.js` |
| R-11 | Brand link `aria-label` "Home" does not contain the visible name (WCAG 2.5.3) (reviewer R-05, verified) | accepted | Speech-input users could not activate it; new key `brand.label` | `src/index.html`, T-22 |
| R-12 | Open mobile menu is taller than a 320 px high viewport and cannot scroll (reviewer R-06, verified: header 456 px) | accepted | Content unreachable in landscape phones; `max-height` and `overflow-y` on `.nav.open` | `src/css/style.css`, T-24 |
| R-13 | After Escape focus stays outside the menu button; resize does not reset `aria-expanded` (reviewer R-07) | corrected | Focus now returns to the button; resize part rejected: on desktop the button is hidden by CSS and the nav is always visible | `src/js/app.js` |
| R-14 | HTML `<title>` differs from the English dictionary title (reviewer R-08, verified) | accepted | One source of truth for the title | `src/index.html` |
| R-15 | CSP only through `<meta>`; `img-src data:` not needed (reviewer R-09) | corrected | `data:` removed; missing headers cannot be set on GitHub Pages, recorded as a limitation | `src/index.html`, `04_testing.md` |
| R-16 | External links could not be checked from the sandbox (reviewer R-10) | open | Cannot verify; the author must open the 4 external links by hand on the hosted site | `docs/06_deployment.md` |

## Accepted, corrected and rejected
First review: 3 accepted, 1 corrected, 2 rejected (R-01 to R-06). Independent review: 6 accepted (R-07, R-08, R-09, R-11, R-12, R-14), 3 corrected (R-10, R-13, R-15), 0 rejected, 1 open (R-16). Reviewer notes with no action (contrast values pass AA, 8 `data-section` blocks and key parity confirmed) are in `ai/exchange-06.md`.
