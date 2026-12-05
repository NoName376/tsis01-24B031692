---
id: 1
date: 2026-12-04
tool: Claude (claude.ai chat, free)
model: Claude Sonnet 5.5
stage: planning
status: real
---
## Prompt summary
Plan the repository structure and build the first version of the static trilingual personal site (`src/`) according to the requirements in `docs/requirements.csv`.

## Exact prompt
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

(Attachments: Lesson_14 slides, TSIS 01 Submission Guide, tsis01 template ZIP, Report_Assignment_06.pdf)

## Complete response
Я собрал репозиторий по шаблону курса: сайт на трёх языках (kk/ru/en) в src/, все документы docs/01–08, requirements.csv, tests.csv, диаграммы, ai/exchange-01…06 и пять файлов в submission/. Отчёт и AI-evidence оформлены в стиле вашего Assignment 06 (Calibri-совместимый шрифт Carlito, тот же заголовок, таблицы, пометки PENDING/LIMITATION).

Что реально проверено: 21 тест в Chromium (Playwright), 20 пройдено; axe-core даёт 0 нарушений в 12 комбинациях. Единственный FAIL (T-15) оставлен специально: в сайте семь личных полей, которые только вы можете заполнить.

Что осталось за рамками этого первого шага и не выдумывалось: публикация на хостинге, ручное тестирование с другим человеком, чекпоинты с преподавателем, независимое ревью кода (вынесено в `ai/exchange-06.md`) и финальный тег `v1.0` после всех проверок.

## Output used
The whole `src/` site, `tools/`, `docs/*`, `submission/*`. The facts about the author were taken only from the attached report; unknown facts were not invented.

## Problems found
The one exchange is a single long request, so planning, implementation, testing and a short review happened in one session. Defect B-1 (untranslated aria-label) was in the first version. The assistant could not deploy, could not do user testing and could not hold teacher checkpoints.

## Changes made
Added aria-label translation (T-20) and noscript notice (T-21) after the self-review. See docs/05_ai_review.md.

## Verification sources
tools/run_tests.py (docs/tests.csv), tools/axe_check.py (docs/evidence/axe_report.txt), docs/evidence/review_probe_*.txt, screenshots in docs/evidence/.
