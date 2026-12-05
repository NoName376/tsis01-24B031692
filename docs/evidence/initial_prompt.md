# Exact initial prompt (session 01, 2026-12-04)

Attachments: Lesson_14_-_Software_Engineering_-_TSIS_01.pdf, TSIS__01_Submission_Guide_1.pdf, tsis01-template_1.zip, Report_Assignment_06.pdf

Message:

> Build the initial static trilingual (kk, ru, en) personal website in `src/` following the course template and `docs/requirements.csv` (AC-01..AC-14).
>
> Repository map:
> - `src/index.html`, `src/css/style.css`, `src/js/content.js`, `src/js/app.js`, `src/assets/monogram.svg`
> - `docs/requirements.csv`, `AGENTS.md`
>
> Constraints:
> - No frameworks, no build step, no external scripts/fonts/images, CSP `default-src 'self'`, no forms/cookies/analytics.
> - Required markers: `data-testid="lang-kk|lang-ru|lang-en"`, `data-testid="menu"`, `data-section` on 8 blocks, translated `alt` on images.
> - Never invent personal facts: keep unknown fields marked for the author to fill.

**Note on prompt engineering:** The initial prompt pairs the course attachments with an explicit repository map, `AC-01..AC-14` constraints, and the privacy/no-fabrication rule so the assistant keeps unknown personal fields marked for the author instead of inventing them.
