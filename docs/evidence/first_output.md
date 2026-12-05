# First usable output

Session date: 2026-12-04. Tool: Claude (Claude Sonnet 5.5).

First usable version = the first state of `src/` that opened in Chromium and passed the language switch: `index.html`, `css/style.css`, `js/content.js` (kk, ru, en, 48 keys each), `js/app.js`, `assets/monogram.svg`. First full test run: 18 of 19 tests passed; the failing test was T-15 (unfilled author fields). The first version still had defect B-1 (untranslated `aria-label`), found later by the review probe (see `review_probe_before.txt`).

Screenshot of the first version at desktop width, Russian: `t01_ru.png`. The Git history of this repository contains the first version as its own commit ("Add first version of trilingual site").
