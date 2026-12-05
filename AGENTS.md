# Agent instructions

## Scope
Static trilingual personal website (kk, ru, en) in `src/`. No frameworks, no build step, no external scripts, fonts or images. Do not add forms, analytics, cookies or login. Never invent personal facts: if a fact is unknown, keep the marker `fill` and ask the author.

## Commands
- Serve: `cd src && python3 -m http.server 8765`
- Tests: `python3 tools/run_tests.py http://localhost:8765/`
- Accessibility: `python3 tools/axe_check.py http://localhost:8765/ <axe.min.js>`
- Diagrams: `python3 tools/render_diagrams.py <mermaid.min.js>`
- PDFs: `python3 tools/build_pdfs.py`

## Conventions
- Texts only in `src/js/content.js`; all three dictionaries keep identical keys.
- Required markers: `data-testid="lang-kk|lang-ru|lang-en"`, `data-testid="menu"`, `data-section` on 8 blocks.
- Every image has alt text (translated); `<meta charset="utf-8">`, viewport and title stay.
- No inline scripts or styles (CSP). External links use https and `rel="noopener noreferrer"`.
- IDs are stable: FR-, NFR-, US-, AC-, T-, R-.
- Report only real tests and real AI exchanges.

## Acceptance criteria
See `docs/requirements.csv` (AC-01..AC-14) and `docs/tests.csv`. All tests pass, axe reports 0 violations, no placeholder text remains.

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
