#!/usr/bin/env python3
"""Automated accessibility scan with axe-core (installed outside the repo: npm i axe-core)."""
import sys, json
from playwright.sync_api import sync_playwright
base = sys.argv[1]; axe = open(sys.argv[2], encoding='utf8').read()
out = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    for scheme in ['light', 'dark']:
        for code in ['kk', 'ru', 'en']:
            for w in (1280, 375):
                ctx = b.new_context(viewport={'width': w, 'height': 800}, color_scheme=scheme)
                pg = ctx.new_page(); pg.goto(base); pg.click(f'[data-testid="lang-{code}"]')
                pg.evaluate(axe)
                r = pg.evaluate("axe.run(document, {runOnly:['wcag2a','wcag2aa','wcag21aa','best-practice']})")
                out[f'{scheme}/{code}/{w}'] = [(v['id'], v['impact'], len(v['nodes'])) for v in r['violations']]
                ctx.close()
    b.close()
for k, v in out.items(): print(k, v)
print('TOTAL violations:', sum(len(v) for v in out.values()))
