# Requirements baseline

## Target audience
Classmates, teachers and possible employers or internship supervisors who open the site on a laptop or a phone. They read Kazakh, Russian or English and have about one minute.

## User goals
Understand who I am and what I study (KBTU), see evidence of skills (projects, subjects), read plans, and contact me safely, in the language they prefer.

## Scope
One static page with 8 content blocks (`data-section`: intro, education, subjects, activities, projects, plans, contact, privacy), three languages (kk, ru, en), light and dark colour schemes, a mobile menu. Hosting: InfinityFree free subdomain over HTTPS. Content is in `src/js/content.js`; behaviour in `src/js/app.js`.

## Constraints
No purchase of hosting, domain or vibe-coding subscription. Free tokens only. Work is individual. Public repository: no secrets and no private data. Deadline 6 December 2026, 23:59 (UTC+5).

## Risks
| ID | Risk | Mitigation |
| --- | --- | --- |
| K-1 | Generated text contains false claims | Only facts the author confirms are published; unknown facts stay marked until the author fills them (AC-14) |
| K-2 | Machine-like or wrong Kazakh translation | Author reviews every kk string before launch (see 02_content_privacy.md) |
| K-3 | Oversharing of personal data | Classification table; NFR-04; test T-12 |
| K-4 | Free hosting limits or outage | Static files only; the same `src/` can be moved to any static host; backup in Git |
| K-5 | Generated code with unneeded dependencies | No packages, no external scripts, fonts or images; CSP `default-src 'self'` |

## Exclusions
No login or admin area (`has_auth=false`), no contact form, no database, no analytics, no cookies, no photographs of other people, no CMS.

## Backlog and iterations
Full list with stable IDs: `docs/requirements.csv` (10 FR, 8 NFR, 6 US, 14 AC). Priorities: high first.

| Iteration | Content | Status |
| --- | --- | --- |
| 1 | FR-01..04, 06, 08..10; NFR-01..05, 08; US-01, 02, 04, 05, 06 | Implemented and tested locally (see 04_testing.md) |
| 2 | FR-05, 07; NFR-06, 07; US-03; AC-12, 13, 14 | Code and tests done; the author's own text for FR-03..05, 07 is still to be added (AC-14 FAIL until then) |

**What changed after each teacher checkpoint:** PENDING (author). No checkpoint had been held when this file was written; see `08_checkpoints.md`. Fill it in after each real checkpoint.
