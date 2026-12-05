# Deployment and launch

## Hosting platforms (all must use HTTPS)
GitHub Pages (free) serves the repository; the site is the `src/` folder. GitHub for the repository. Vibe-coding platform: Claude (chat and Claude Code session). No purchase. InfinityFree was planned at first and is **not** used.

## Public URL
https://noname376.github.io/tsis01-24B031692/src/ (HTTPS, provided by GitHub Pages; the address without the trailing slash redirects to it).

## Release tag
`v1.0` tagged on the release commit; its 40-character SHA from `git rev-parse v1.0` is recorded in `submission/04_Demo.txt`. Push with `git push --force-with-lease origin main && git push origin v1.0`.

## Launch date
2026-12-06 (given by the author).

## Screenshots
Local screenshots (not the hosted site): `docs/evidence/t01_ru.png`, `t02_kk.png`, `t03_en.png`, `t05_mobile_ru.png`, `t06_menu.png`. PENDING (author): add screenshots of the hosted site.

## Checks on hosted site
PENDING (author). The assistant's sandbox cannot open the hosted address (outgoing requests go through an allowlist), so no result is claimed. Run from your own computer:
`python3 tools/run_tests.py https://noname376.github.io/tsis01-24B031692/src/ --env deployed` and
`python3 tools/axe_check.py https://noname376.github.io/tsis01-24B031692/src/ <path to axe.min.js>`.
The deployed run writes `docs/tests_deployed.csv`. Then check by hand in all three languages on a phone: Kazakh letters, menu, the 4 external links (R-16), and that the address shows a lock (HTTPS).

## Hosting limitations
GitHub Pages does not let the owner set response headers: CSP works only through the `<meta>` tag, and `frame-ancestors`, HSTS and `X-Content-Type-Options` cannot be added. The site lives under the `/src/` path of the repository site. Pages may need a minute to publish after a push and can be briefly unavailable.
