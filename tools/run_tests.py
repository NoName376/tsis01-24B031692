#!/usr/bin/env python3
"""Run the website tests in a real browser and write docs/tests.csv.
Usage: python3 tools/run_tests.py <base_url> [--env local|deployed]
Every row in tests.csv comes from an actual run of this script."""
import csv, re, sys, json, subprocess, datetime, pathlib, urllib.request, urllib.parse
from playwright.sync_api import sync_playwright

BASE = sys.argv[1].rstrip('/') + '/'
ENV = sys.argv[sys.argv.index('--env') + 1] if '--env' in sys.argv else 'local'
ROOT = pathlib.Path(__file__).resolve().parent.parent
EV = ROOT / 'docs' / 'evidence'
EV.mkdir(parents=True, exist_ok=True)
TODAY = datetime.date.today().isoformat()
SECTIONS = ['intro','education','subjects','activities','projects','plans','contact','privacy']
rows = []

def rec(tid, ac, cat, steps, expected, fn, evidence='', fix=''):
    try:
        actual = fn()
        ok = actual is True or (isinstance(actual, tuple) and actual[0])
        text = actual[1] if isinstance(actual, tuple) else ('as expected' if ok else 'not as expected')
    except Exception as e:  # noqa
        ok, text = False, 'error: ' + str(e).splitlines()[0][:150]
    rows.append(dict(test_id=tid, ac_id=ac, category=cat, steps=steps, expected=expected, actual=text,
                     result='PASS' if ok else 'FAIL', date=TODAY, evidence=evidence, fix=fix))
    print(tid, 'PASS' if ok else 'FAIL', '-', text)

def fresh(browser, w=1280, h=800, **kw):
    ctx = browser.new_context(viewport={'width': w, 'height': h}, **kw)
    page = ctx.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('console', lambda m: errors.append(m.text) if m.type == 'error' else None)
    page.goto(BASE, wait_until='load')
    return ctx, page, errors

def lang_of(page): return page.evaluate('document.documentElement.lang')

with sync_playwright() as p:
    b = p.chromium.launch()

    def t_lang(code, marker, shot):
        def f():
            ctx, pg, err = fresh(b)
            pg.click(f'[data-testid="lang-{code}"]')
            h2 = pg.inner_text('#h-education'); title = pg.title(); lg = lang_of(pg)
            pg.screenshot(path=str(EV / shot), full_page=True)
            ctx.close()
            ok = lg == code and marker in h2 and not err
            return ok, f'html lang={lg}; education heading="{h2}"; title="{title[:40]}"'
        return f
    rec('T-01','AC-01','language','Open home, click RU','html lang=ru, Russian text and title', t_lang('ru','Образование','t01_ru.png'), 'docs/evidence/t01_ru.png')
    rec('T-02','AC-02','language','Open home, click KK','html lang=kk, Kazakh text and title', t_lang('kk','Білім','t02_kk.png'), 'docs/evidence/t02_kk.png')
    def t_en():
        ctx, pg, err = fresh(b)
        pg.click('[data-testid="lang-ru"]'); pg.click('[data-testid="lang-en"]')
        h = pg.inner_text('#h-education'); l = lang_of(pg); pg.screenshot(path=str(EV / 't03_en.png'), full_page=True); ctx.close()
        return (l == 'en' and h == 'Education' and not err), f'html lang={l}; heading="{h}"'
    rec('T-03','AC-03','language','Open home, click RU then EN','html lang=en, English text', t_en, 'docs/evidence/t03_en.png')

    def t_kk_glyphs():
        ctx, pg, _ = fresh(b); pg.click('[data-testid="lang-kk"]')
        txt = pg.inner_text('body'); ctx.close()
        found = sorted(set(re.findall(r'[ӘәҒғҚқҢңӨөҰұҮүҺһІі]', txt)))
        return len(found) >= 6, 'Kazakh letters rendered in page text: ' + ''.join(found)
    rec('T-04','AC-02','language','Switch to KK, read page text','Kazakh-specific letters present (UTF-8 OK)', t_kk_glyphs)

    def t_no_hscroll():
        bad = []
        for code in ['kk','ru','en']:
            ctx, pg, _ = fresh(b, 375, 700); pg.click('[data-testid="lang-%s"]' % code)
            sw = pg.evaluate('document.documentElement.scrollWidth')
            if code == 'ru': pg.screenshot(path=str(EV / 't05_mobile_ru.png'), full_page=True)
            if sw > 375: bad.append((code, sw))
            ctx.close()
        return not bad, 'scrollWidth<=375 in kk, ru, en' if not bad else f'overflow: {bad}'
    rec('T-05','AC-04','responsive','375 px wide, open page in each language','No horizontal scrolling', t_no_hscroll, 'docs/evidence/t05_mobile_ru.png')

    def t_menu():
        ctx, pg, _ = fresh(b, 375, 700)
        vis_before = pg.is_visible('#nav'); pg.click('[data-testid="menu"]')
        vis_open = pg.is_visible('#nav'); pg.click('#nav a[href="#projects"]')
        pg.wait_for_timeout(600)
        closed = not pg.is_visible('#nav'); y = pg.evaluate("document.getElementById('projects').getBoundingClientRect().top")
        pg.screenshot(path=str(EV / 't06_menu.png')); ctx.close()
        return (not vis_before and vis_open and closed and y < 200), f'menu hidden={not vis_before}, open={vis_open}, closed after click={closed}, projects top={int(y)}px'
    rec('T-06','AC-05','navigation','375 px: tap Menu, tap Projects','Menu opens, page scrolls to Projects, menu closes', t_menu, 'docs/evidence/t06_menu.png')

    def t_sections():
        ctx, pg, _ = fresh(b)
        missing = [s for s in SECTIONS if pg.locator(f'[data-section="{s}"]').count() != 1]
        ctx.close(); return not missing, 'all 8 data-section blocks present once' if not missing else f'missing {missing}'
    rec('T-07','AC-06','content','Open home, query data-section blocks','8 required blocks present', t_sections)

    def t_ext_links():
        ctx, pg, _ = fresh(b)
        links = pg.eval_on_selector_all('a[target="_blank"], a[href^="http"]', 'els=>els.map(e=>[e.href,e.rel,e.target])')
        ctx.close()
        bad = [l for l in links if not l[0].startswith('https://') or 'noopener' not in l[1]]
        return (len(links) >= 3 and not bad), f'{len(links)} external links, all https with rel=noopener' if not bad else f'bad: {bad}'
    rec('T-08','AC-07','links','List all external links','Every external link uses https and rel=noopener', t_ext_links)

    def t_assets():
        ctx, pg, err = fresh(b)
        urls = pg.eval_on_selector_all('[src],link[href],a[href]', 'els=>els.map(e=>e.src||e.href)')
        ids = pg.eval_on_selector_all('[id]', 'els=>els.map(e=>e.id)')
        html = pg.content(); ctx.close()
        bad = []
        for u in sorted(set(urls)):
            if u.startswith(BASE.rstrip('/')) or u.startswith(BASE):
                base_u = u.split('#')[0].split('?')[0]
                if base_u in (BASE, BASE.rstrip('/')): 
                    frag = u.split('#')[1] if '#' in u else ''
                    if frag and frag not in ids: bad.append(u)
                    continue
                try:
                    if urllib.request.urlopen(base_u, timeout=15).status != 200: bad.append(u)
                except Exception: bad.append(u)
        insecure = re.findall(r'(?:src|href)="http://[^"]+', html)
        return (not bad and not insecure and not err), f'{len(set(urls))} URLs checked; broken={bad}; http://={insecure}; console errors={len(err)}'
    rec('T-09','AC-08','links','Request every internal link and asset; check anchors','All return 200; no http:// assets; no console errors', t_assets)

    def t_basic_meta():
        res = []
        for code in ['kk','ru','en']:
            ctx, pg, _ = fresh(b); pg.click(f'[data-testid="lang-{code}"]')
            noalt = pg.eval_on_selector_all('img', 'els=>els.filter(e=>!e.getAttribute("alt")).length')
            cs = pg.evaluate("document.characterSet"); vp = pg.locator('meta[name=viewport]').count()
            meta_cs = pg.locator('meta[charset]').get_attribute('charset')
            res.append((code, noalt == 0 and cs == 'UTF-8' and vp == 1 and meta_cs.lower()=='utf-8' and len(pg.title()) > 10)); ctx.close()
        return all(r[1] for r in res), 'alt text, charset utf-8, viewport and title OK in kk, ru, en' if all(r[1] for r in res) else str(res)
    rec('T-10','AC-09','accessibility','In each language check img alt, charset, viewport, title','All present and non-empty', t_basic_meta)

    def t_keyboard():
        ctx, pg, _ = fresh(b)
        pg.keyboard.press('Tab'); first = pg.evaluate('document.activeElement.className')
        for _ in range(12):
            if pg.evaluate("document.activeElement.getAttribute('data-testid')") == 'lang-ru': break
            pg.keyboard.press('Tab')
        on_ru = pg.evaluate("document.activeElement.getAttribute('data-testid')") == 'lang-ru'
        pg.keyboard.press('Enter')
        ok = on_ru and lang_of(pg) == 'ru' and pg.get_attribute('[data-testid="lang-ru"]', 'aria-pressed') == 'true'
        ctx.close(); return ok, f'skip link first="{first}"; Tab reached RU; Enter switched; aria-pressed updated'
    rec('T-11','AC-10','accessibility','Press Tab until RU is focused, press Enter','RU reachable and operable by keyboard; aria-pressed=true', t_keyboard)

    def t_privacy():
        out = []
        for code in ['kk','ru','en']:
            ctx, pg, _ = fresh(b); pg.click(f'[data-testid="lang-{code}"]')
            txt = pg.inner_text('body'); sec = pg.inner_text('[data-section="privacy"]')
            phone = re.search(r'(\+?\d[\d\s\-()]{9,})', txt); mail = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', txt)
            out.append(len(sec) > 80 and not phone and not mail); ctx.close()
        return all(out), 'privacy text present; no phone or e-mail pattern in kk, ru, en'
    rec('T-12','AC-11','privacy','Read privacy block; scan text for phone/e-mail','Statement present; no phone or e-mail published', t_privacy)

    def t_persist():
        ctx, pg, _ = fresh(b); pg.click('[data-testid="lang-kk"]')
        pg.goto(BASE, wait_until='load'); first = lang_of(pg)
        pg.reload(); second = lang_of(pg); ctx.close()
        return first == 'kk' and second == 'kk', f'after reload lang={first}/{second}'
    rec('T-13','AC-12','language','Select KK, open the site again, reload','Language stays KK', t_persist)

    def t_invalid():
        ctx = b.new_context(); pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(BASE + '?lang=xx"><script>1</script>', wait_until='load'); l1 = lang_of(pg)
        pg.close(); ctx.close()
        ctx = b.new_context(); ctx.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('blocked')}})")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e))); pg.goto(BASE, wait_until='load')
        pg.click('[data-testid="lang-ru"]'); l2 = lang_of(pg); ctx.close()
        return (l1 == 'en' and l2 == 'ru' and not errs), f'bad ?lang -> {l1}; blocked storage still switches to {l2}; page errors={errs}'
    rec('T-14','AC-13','error handling','Open ?lang=xx"><script>; block localStorage and switch to RU','Falls back to EN; no crash; switch works without storage', t_invalid)

    def t_fill():
        left = {}
        for code in ['kk','ru','en']:
            ctx, pg, _ = fresh(b); pg.click(f'[data-testid="lang-{code}"]')
            left[code] = len(re.findall(r'\[(?:to be added by the author|будет добавлено автором|автор қосады)\]', pg.inner_text('body'))); ctx.close()
        return sum(left.values()) == 0, f'unfilled author fields left: {left}'
    rec('T-15','AC-14','content','Read all sections in every language','No placeholder text remains', t_fill, '', 'Fill src/js/content.js fields marked "fill" and the matching src/index.html entries')

    def t_parity():
        import json, subprocess
        js = (ROOT/'src'/'js'/'content.js').read_text(encoding='utf8')
        out = subprocess.run(['node','-e', "global.window={};eval(require('fs').readFileSync(process.argv[1],'utf8'));console.log(JSON.stringify(window.I18N))", str(ROOT/'src'/'js'/'content.js')],capture_output=True,text=True).stdout
        d = json.loads(out); en = set(d['en']); miss = {k: sorted(en ^ set(d[k])) for k in ['ru','kk']}
        same = {k: sorted(x for x in en if d[k][x] == d['en'][x] and x not in ('name','projects.p1.t')) for k in ['ru','kk']}
        same = {k: [x for x in v if x not in ('fill',)] for k, v in same.items()}
        return (not any(miss.values()) and not any(same.values())), f'keys per language: {[len(d[k]) for k in d]}; missing={miss}; identical-to-English={same}'
    rec('T-16','AC-01','language','Compare translation keys of kk, ru, en','Same keys; no untranslated string',t_parity)

    def t_html_keys():
        ctx, pg, _ = fresh(b)
        keys = pg.eval_on_selector_all('[data-i18n]', 'els=>[...new Set(els.map(e=>e.getAttribute("data-i18n")))]')
        keys += [x.split(':')[1] for x in pg.eval_on_selector_all('[data-i18n-attr]', 'els=>els.map(e=>e.getAttribute("data-i18n-attr"))')]
        ctx.close()
        import json, subprocess
        out = subprocess.run(['node','-e', "global.window={};eval(require('fs').readFileSync(process.argv[1],'utf8'));console.log(JSON.stringify(window.I18N))", str(ROOT/'src'/'js'/'content.js')],capture_output=True,text=True).stdout
        d = json.loads(out); missing = [k for k in keys if any(k not in d[l] for l in d)]
        return not missing, f'{len(set(keys))} keys used in HTML; missing in dictionaries={missing}'
    rec('T-17','AC-01','language','Collect data-i18n keys from the page and look them up','Every key exists in kk, ru and en', t_html_keys)

    def t_weight():
        ctx, pg, _ = fresh(b)
        total = 0
        for u in pg.evaluate("performance.getEntriesByType('resource').map(e=>e.transferSize||e.encodedBodySize)"): total += u
        t = pg.evaluate("performance.getEntriesByType('navigation')[0].loadEventEnd"); ctx.close()
        return (total < 150000 and t < 3000), f'resources {total/1024:.1f} KB; load event at {t:.0f} ms (limit 150 KB, 3000 ms)'
    rec('T-18','','performance','Load home page, sum resource sizes','Under 150 KB and 3 s',t_weight)

    def t_nav_order():
        ctx, pg, _ = fresh(b, 1280, 800)
        hrefs = pg.eval_on_selector_all('#nav a', 'els=>els.map(e=>e.getAttribute("href").slice(1))'); ctx.close()
        return hrefs == SECTIONS, f'nav targets: {hrefs}'
    rec('T-19','AC-06','navigation','Desktop: read nav links','Nav lists the 8 sections in order', t_nav_order)

    def t_aria():
        bad = []
        for code, home in [('ru','Главная'),('kk','Басты бет'),('en','Home')]:
            ctx, pg, _ = fresh(b); pg.click(f'[data-testid="lang-{code}"]')
            labels = pg.eval_on_selector_all('[aria-label]', 'els=>els.map(e=>e.getAttribute("aria-label"))')
            if not any(l.endswith(home) for l in labels) or (code != 'en' and any(l.endswith('Home') for l in labels)): bad.append((code, labels))
            ctx.close()
        return not bad, 'aria-labels follow the selected language in kk, ru, en' if not bad else str(bad)
    rec('T-20','AC-09','accessibility','Switch language, read aria-label values','Accessible names are translated too', t_aria, 'docs/evidence/review_probe_before.txt', 'src/index.html: brand link got data-i18n-attr')

    def t_nojs():
        ctx = b.new_context(java_script_enabled=False); pg = ctx.new_page(); pg.goto(BASE, wait_until='load')
        txt = pg.inner_text('body'); n = pg.locator('[data-section]').count(); ctx.close()
        return ('Education' in txt and 'JavaScript' in txt and n == 8), f'without JavaScript: English text and notice shown, {n} sections'
    rec('T-21','','error handling','Disable JavaScript and open the page','English content and a notice are shown', t_nojs, '', '')

    def t_label_in_name():
        bad = []
        for code in ('kk', 'ru', 'en'):
            ctx, pg, _ = fresh(b); pg.click(f'[data-testid="lang-{code}"]')
            vis = pg.inner_text('.brand-name').strip(); lab = pg.get_attribute('a.brand', 'aria-label')
            if vis not in lab: bad.append((code, vis, lab))
            ctx.close()
        return not bad, 'brand link accessible name contains its visible text in kk, ru, en' if not bad else str(bad)
    rec('T-22','AC-09','accessibility','Switch language, compare visible brand text and aria-label','Accessible name contains the visible text (WCAG 2.5.3)', t_label_in_name, '', 'src/index.html: brand.label key (review R-05)')

    def t_bad_lang_ru_browser():
        ctx = b.new_context(locale='ru-RU'); pg = ctx.new_page(); pg.goto(BASE + '?lang=xx', wait_until='load')
        l1 = lang_of(pg)
        pg.goto(BASE, wait_until='load'); pg.evaluate('localStorage.clear()')
        ctx.close()
        return l1 == 'en', f'?lang=xx in a Russian browser -> html lang={l1}'
    rec('T-23','AC-13','error handling','Russian browser, open ?lang=xx','Falls back to English, not to the browser language', t_bad_lang_ru_browser, '', 'src/js/app.js fromQuery (review R-01)')

    def t_short_viewport_menu():
        res = []
        for w, h in ((667, 320), (375, 667)):
            ctx, pg, _ = fresh(b, w, h); pg.click('[data-testid="menu"]')
            r = pg.evaluate("(()=>{const n=document.getElementById('nav');const hd=document.querySelector('header');const b=hd.getBoundingClientRect();return [b.height, innerHeight, n.scrollHeight>n.clientHeight]})()")
            res.append((w, h, r)); ctx.close()
        ok = all(r[0] <= r[1] + 1 for _, _, r in res)
        return ok, f'open menu: header height vs viewport {res}'
    rec('T-24','AC-04','responsive','Landscape phone 667x320: open the menu','Open menu fits the viewport (scrolls inside), page stays reachable', t_short_viewport_menu, '', 'src/css/style.css .nav.open max-height (review R-06)')

    def t_kk_no_ru_words():
        out = subprocess.run(['node','-e', "global.window={};eval(require('fs').readFileSync(process.argv[1],'utf8'));console.log(JSON.stringify(window.I18N.kk))", str(ROOT/'src'/'js'/'content.js')],capture_output=True,text=True).stdout
        kk = json.loads(out)
        bad = {k: v for k, v in kk.items() if re.search(r'сквозн|\bи\b|\bили\b|\bдля\b|\bчтобы\b|\bчерез\b|[ёщ]', v.lower())}
        return not bad, 'no Russian-only words or letters (ё, щ, и, или, для, чтобы) in the Kazakh dictionary' if not bad else str(list(bad))
    rec('T-25','AC-01','language','Scan the Kazakh dictionary for Russian-only letters and words','None found', t_kk_no_ru_words, '', 'src/js/content.js (review R-02)')

    b.close()

fields = ['test_id','ac_id','category','steps','expected','actual','result','date','evidence','fix']
out = ROOT / 'docs' / ('tests.csv' if ENV == 'local' else 'tests_deployed.csv')
with open(out, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
print(f'\n{sum(r["result"]=="PASS" for r in rows)}/{len(rows)} passed -> {out}')
