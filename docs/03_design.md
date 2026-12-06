# Design

## Sitemap and wireframes
Sources and images are in `docs/diagrams/`: `sitemap.mmd`, desktop and mobile wireframes `wireframe_desktop.svg`, `wireframe_mobile.svg` (PNG copies rendered for the report).

## UML diagrams
- Use cases: `usecases.mmd`
- Sequence (language switch): `sequence_language_switch.mmd`
- Components: `components.mmd`

All three are editable Mermaid sources; `tools/render_diagrams.py` renders them.

## Architecture and page structure
A static single page: `index.html` (semantic header, nav, main with 8 `section` elements, footer), `css/style.css` (CSS variables, mobile-first, one breakpoint at 900 px, light and dark scheme), `js/content.js` (the three dictionaries), `js/app.js` (language, menu). No framework, no build step, no package. The `src/` folder is published as is (GitHub Pages).

## Navigation
Anchor links `#intro` ... `#privacy` (plain hashes). On screens under 900 px a Menu button (`data-testid="menu"`, `aria-expanded`) opens the list; choosing a link closes it, and Escape closes it. A skip link is the first focusable element. The language buttons stay in the sticky header on every screen size.

## Language switching
The HTML holds English text as a no-script fallback. Each translatable element has `data-i18n="key"` (or `data-i18n-attr="attribute:key"`). `app.js` chooses the language in this order: `?lang=` (an invalid value means English), saved choice, browser language, English. It then sets `html lang`, `title`, the meta description, all texts and `aria-pressed`, and updates the address with `?lang=`. Any unknown value falls back to English.

## Storage
Only `localStorage` key `site-lang` in the visitor's browser (language code). Reads and writes are in try/catch, so blocked storage does not break the page (T-14). No cookies, no server storage, no database.

## Design decisions and trade-offs
| ID | Decision | Alternative | Trade-off |
| --- | --- | --- | --- |
| D-1 | One page with 8 sections and client-side language switching | Three folders `/kk`, `/ru`, `/en` with separate pages | Pros: no reload, one source of truth, about 28 KB total, simple upload. Cons: search engines see English text first; without JavaScript only English is shown. Accepted because the audience is human and the page is small |
| D-2 | System font stack and no external fonts, scripts or images | Google Fonts and a CSS framework (allowed by the assignment) | Pros: HTTPS-only, no tracking, CSP `default-src 'self'`, fast. Cons: typography differs between devices |
| D-3 | Texts in `content.js` rather than inside HTML | Translating HTML in place | Pros: parity can be tested by key (T-16, T-17); one file to edit. Cons: English duplicated in HTML as fallback |
| D-4 | Unknown personal facts are marked, not invented | Generating plausible text | Pros: no false claims. Cons: the page was not final until the author filled it (AC-14, now met) |

## Reused components
None. No framework, library, font or image is reused. Development tools (not shipped): Playwright, axe-core 4.10.2 (MPL-2.0), Mermaid 10.9.3 (MIT). See LICENSES.md.

## Implementation (vibe-coded)
**Tool** Claude (Claude Sonnet 5.5) in the Claude chat interface, free access, no purchase. **Initial prompt and first usable output** are saved unchanged in `docs/evidence/initial_prompt.md` and `docs/evidence/first_output.md`; the full exchange is `ai/exchange-01.md`.

**Context given to the assistant** The assignment slides, the submission guide, the course template (repository structure, file formats, automated-check markers) and the author's Assignment 06 report as a style reference and as a source of real facts.

**Inspection of generated files** 6 source files in `src/`: `index.html`, `css/style.css`, `js/content.js`, `js/app.js`, `assets/monogram.svg` (about 37 KB of source, 28 KB transferred). No dependency, no package manager, no external URL except the author's own project links. No secrets. Unused code: none found.

**Files**
| File | Responsibility |
| --- | --- |
| `src/index.html` | Semantic structure, 8 `data-section` blocks, test markers, CSP meta |
| `src/js/content.js` | The three dictionaries (kk, ru, en), 53 keys each |
| `src/js/app.js` | Language selection, DOM update, mobile menu; storage in try/catch |
| `src/css/style.css` | Tokens, layout, light and dark scheme |
| `tools/*.py` | Test runner, accessibility scan, diagram renderer, PDF builders (not uploaded to the host) |

## Three-language experience
Navigation labels, buttons, accessible names (aria-label, alt), page title and meta description exist in kk, ru and en. The page declares `<meta charset="utf-8">` and sets `html lang`. Kazakh letters were checked in the rendered page text (T-04). Terminology is fixed per language (for example KBTU = ҚБТУ / КБТУ). LIMITATION: the assistant produced the first translations; the author must read and correct them (see 02_content_privacy.md, K-2). The site has no validation messages because it has no form.
