# TSIS #01 personal website

## Student
Bakhramov Abdulaziz, 24B031692, KBTU, Software Engineering. Practice group: Thu, 14 - 17.

## Links
- Website: https://noname376.github.io/tsis01-24B031692/src/ (GitHub Pages, HTTPS; launched 2026-12-06)
- Repository: https://github.com/NoName376/tsis01-24B031692 (confirmed by the author)
- Vibe-coding platform: Claude (Claude Sonnet 5.5), chat interface, free use

## Scope
A trilingual (kk, ru, en) static personal website with 8 content blocks, a mobile menu, light and dark scheme. No login, form, database, cookies or external resources. Requirements: `docs/requirements.csv`.

## How to run
```
cd src
python3 -m http.server 8765        # open http://localhost:8765/
```
Tests (Python 3, `pip install playwright`, `playwright install chromium`):
```
python3 tools/run_tests.py http://localhost:8765/                 # writes docs/tests.csv
python3 tools/axe_check.py http://localhost:8765/ path/to/axe.min.js
python3 tools/build_pdfs.py                                       # builds submission/*.pdf and .pptx inputs
```
Hosting: GitHub Pages serves the repository; the site is the `src/` folder (`/src/` in the URL). Any static host works with the contents of `src/`.

## Repository map
```
src/            website files (published through GitHub Pages)
docs/           numbered documents 01-08, requirements.csv, tests.csv, diagrams/, evidence/
ai/             exchange-01.md ... exchange-06.md
tools/          test runner, axe scan, diagram renderer, PDF builder
submission/     01_Report.pdf, 02_Source.txt, 03_AI_Evidence.pdf, 04_Demo.txt, 05_presentation.pptx
```

## Before tagging v1.0 (author checklist)
1. [done] The 7 personal fields are filled and confirmed by the author; `T-15` passes.
2. [author] Read once more the Kazakh and Russian texts (a Kazakh wording issue was already fixed after the independent review, R-02/R-03).
3. [done] Site published on GitHub Pages (2026-12-06). [author] Run the tests on the hosted URL (my sandbox cannot reach it): `python3 tools/run_tests.py https://noname376.github.io/tsis01-24B031692/src/ --env deployed`, then copy the result into `docs/06_deployment.md`.
4. [done] Peer checkpoints and one manual test (see `docs/04_testing.md`, `docs/08_checkpoints.md`). No teacher checkpoint was held; the files say so.
5. [done] Independent review and AI exchanges 02-06 (`ai/`, `docs/05_ai_review.md`).
6. [done] `v1.0` tagged and its 40-character SHA recorded in `submission/04_Demo.txt`. [author] Push `main` and `v1.0` to GitHub, then submit the form.

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.
