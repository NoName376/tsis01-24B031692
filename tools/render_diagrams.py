#!/usr/bin/env python3
"""Render .mmd (mermaid.js from npm) and .svg wireframes to PNG for the PDF report.
Usage: python3 tools/render_diagrams.py <path to mermaid.min.js>"""
import sys, pathlib, html
from playwright.sync_api import sync_playwright
D = pathlib.Path(__file__).resolve().parent.parent / 'docs' / 'diagrams'
mer = sys.argv[1]
with sync_playwright() as p:
    b = p.chromium.launch()
    for f in sorted(D.glob('*.mmd')):
        pg = b.new_page(viewport={'width': 1100, 'height': 700}, device_scale_factor=2)
        pg.set_content(f'<html><body style="margin:12px;background:#fff"><pre class="mermaid">{html.escape(f.read_text(encoding="utf8"))}</pre></body></html>')
        pg.add_script_tag(path=mer)
        pg.evaluate("mermaid.initialize({startOnLoad:false,theme:'neutral'}); mermaid.run()")
        pg.wait_for_selector('pre.mermaid svg', timeout=20000)
        pg.locator('pre.mermaid').screenshot(path=str(f.with_suffix('.png')))
        print('rendered', f.name); pg.close()
    for f in sorted(D.glob('*.svg')):
        pg = b.new_page(device_scale_factor=2); pg.set_content(f'<body style="margin:0">{f.read_text(encoding="utf8")}</body>')
        pg.locator('svg').screenshot(path=str(f.with_suffix('.png'))); print('rendered', f.name); pg.close()
    b.close()
