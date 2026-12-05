#!/usr/bin/env python3
"""Build submission/01_Report.pdf and submission/03_AI_Evidence.pdf from docs/*.md, docs/*.csv, docs/evidence and ai/*.md.
The Markdown and CSV files are the working sources; the PDFs only restate them. Requires reportlab and the Carlito font (Calibri metrics)."""
import re, csv, json, pathlib
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether, Preformatted
from xml.sax.saxutils import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
FD = pathlib.Path('/usr/share/fonts/truetype/crosextra/')
if FD.exists():
    fonts = [('C', str(FD / 'Carlito-Regular.ttf')), ('C-B', str(FD / 'Carlito-Bold.ttf')),
             ('C-I', str(FD / 'Carlito-Italic.ttf')), ('C-BI', str(FD / 'Carlito-BoldItalic.ttf'))]
    mono = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
else:
    WFD = pathlib.Path('C:/Windows/Fonts')
    fonts = [('C', str(WFD / 'calibri.ttf')), ('C-B', str(WFD / 'calibrib.ttf')),
             ('C-I', str(WFD / 'calibrii.ttf')), ('C-BI', str(WFD / 'calibriz.ttf'))]
    mono = str(WFD / 'consola.ttf')
for n, fp in fonts:
    pdfmetrics.registerFont(TTFont(n, fp))
pdfmetrics.registerFont(TTFont('M', mono))
pdfmetrics.registerFontFamily('C', normal='C', bold='C-B', italic='C-I', boldItalic='C-BI')

BLUE = colors.HexColor('#DCE6F2'); GRID = colors.HexColor('#808080')
body = ParagraphStyle('b', fontName='C', fontSize=11, leading=14.2, spaceAfter=6)
cell = ParagraphStyle('c', fontName='C', fontSize=8.6, leading=10.4)
cellb = ParagraphStyle('cb', parent=cell, fontName='C-B')
h1 = ParagraphStyle('h1', fontName='C-B', fontSize=14, leading=17, spaceBefore=14, spaceAfter=7)
cap = ParagraphStyle('cap', parent=body, fontName='C-B', spaceBefore=6, spaceAfter=3)
bul = ParagraphStyle('bl', parent=body, leftIndent=18, bulletIndent=6, spaceAfter=3)
code = ParagraphStyle('code', fontName='M', fontSize=7.6, leading=9.6, textColor=colors.black, leftIndent=4)
pend = ParagraphStyle('pend', parent=body, textColor=colors.HexColor('#9C0006'), fontName='C-B')

def inline(t):
    spans = []
    def keep(m):
        spans.append('<font name="M" size="9">%s</font>' % escape(m.group(1))); return '\x00%d\x00' % (len(spans) - 1)
    t = re.sub(r'`(.+?)`', keep, t)
    t = escape(t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<![\w*])\*([^*\n]+?)\*(?![\w*])', r'<i>\1</i>', t)
    t = re.sub(r'\b(PENDING(?: \(author\))?|LIMITATION|SIMULATED)\b', r'<font color="#9C0006"><b>\1</b></font>', t)
    return re.sub(r'\x00(\d+)\x00', lambda m: spans[int(m.group(1))], t)

def widths(rows, total):
    n = len(rows[0])
    mn = [max([min(max((len(x) for x in r[i].replace('`', '').split()), default=1), 22) for r in rows]) * 4.4 + 8 for i in range(n)]
    want = [max(min(sum(len(r[i]) for r in rows) / len(rows), 70), 6) for i in range(n)]
    base = sum(mn)
    if base >= total: return [total * x / base for x in mn]
    extra = total - base; sw = sum(want)
    return [mn[i] + extra * want[i] / sw for i in range(n)]

def table(rows, total=451):
    data = [[Paragraph(inline(c), cellb if i == 0 else cell) for c in r] for i, r in enumerate(rows)]
    t = Table(data, colWidths=widths(rows, total), repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), BLUE), ('GRID', (0, 0), (-1, -1), .5, GRID), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                           ('LEFTPADDING', (0, 0), (-1, -1), 3), ('RIGHTPADDING', (0, 0), (-1, -1), 3), ('TOPPADDING', (0, 0), (-1, -1), 1.5), ('BOTTOMPADDING', (0, 0), (-1, -1), 2)]))
    return t

def img(path, maxw=451, maxh=420):
    from PIL import Image as PI
    w, h = PI.open(path).size; k = min(maxw / w, maxh / h, 1.0 if w < 700 else 9)
    k = min(maxw / w, maxh / h); return Image(str(path), w * k, h * k)

def blocks(md):
    out, lines, i = [], md.split('\n'), 0
    while i < len(lines):
        l = lines[i]
        if not l.strip(): i += 1; continue
        if l.startswith('```'):
            j = i + 1; buf = []
            while j < len(lines) and not lines[j].startswith('```'): buf.append(lines[j]); j += 1
            out.append(('code', '\n'.join(buf))); i = j + 1; continue
        if l.startswith('|'):
            buf = []
            while i < len(lines) and lines[i].startswith('|'): buf.append(lines[i]); i += 1
            rows = [[c.strip() for c in r.strip().strip('|').split('|')] for r in buf if not re.match(r'^\|\s*-', r)]
            out.append(('table', rows)); continue
        if l.startswith('#'):
            out.append(('h', l.lstrip('#').strip())); i += 1; continue
        if re.match(r'^(- |\d+\. )', l):
            buf = []
            while i < len(lines) and re.match(r'^(- |\d+\. )', lines[i]): buf.append(re.sub(r'^(- |\d+\. )', '', lines[i])); i += 1
            out.append(('ul', buf)); continue
        buf = []
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(('#', '|', '```')) and not re.match(r'^(- |\d+\. )', lines[i]): buf.append(lines[i]); i += 1
        out.append(('p', ' '.join(buf)))
    return out

def render(md, runin=True):
    fl, bl = [], blocks(md); i = 0
    while i < len(bl):
        k, v = bl[i]
        if k == 'h':
            if runin and i + 1 < len(bl) and bl[i + 1][0] == 'p':
                fl.append(Paragraph('<b>%s</b> %s' % (escape(v), inline(bl[i + 1][1])), body)); i += 2; continue
            fl.append(Paragraph(inline(v), cap))
        elif k == 'p': fl.append(Paragraph(inline(v), body))
        elif k == 'ul':
            for t in v: fl.append(Paragraph(inline(t), bul, bulletText='•'))
        elif k == 'table': fl.append(table(v)); fl.append(Spacer(1, 6))
        elif k == 'code': fl.append(Preformatted(v, code)); fl.append(Spacer(1, 4))
        i += 1
    return fl

def sections(md):
    parts = re.split(r'^## ', md, flags=re.M); d = {}
    for p in parts[1:]:
        t, _, b = p.partition('\n'); d[t.strip()] = b.strip()
    return d

def header(flow, extra_title):
    sub = json.loads((ROOT / 'submission.json').read_text(encoding='utf8'))
    for t in ['Bakhramov Abdulaziz', '24B031692', 'Practice: Thursday 14:00 – 17:00', 'Used model: Claude Sonnet 5.5.',
              'Link: https://noname376.github.io/tsis01-24B031692/src/ (GitHub Pages, HTTPS)',
              'Github: ' + sub['repo_url']]:
        flow.append(Paragraph(inline(t), ParagraphStyle('hd', parent=body, spaceAfter=0)))
    flow.append(Spacer(1, 6))

def build(path, flow):
    doc = SimpleDocTemplate(str(path), pagesize=A4, leftMargin=72, rightMargin=72, topMargin=60, bottomMargin=60, title=path.stem, author='Bakhramov Abdulaziz')
    doc.build(flow)

def read(p): return (ROOT / p).read_text(encoding='utf8')

def report():
    D = 'docs/'; f = []
    header(f, '')
    tests = list(csv.DictReader(open(ROOT / 'docs/tests.csv', encoding='utf8')))
    req = list(csv.DictReader(open(ROOT / 'docs/requirements.csv', encoding='utf8')))
    npass = sum(t['result'] == 'PASS' for t in tests)
    cnt = lambda ty: sum(r['type'] == ty for r in req)
    f.append(Paragraph(inline('**Assignment #TSIS 01: Vibe-coded personal website** (requirements, design, coding, testing, review and launch as one traceable process). Application: personal website of the author in Kazakh, Russian and English. '
        'It is a static page with 8 content blocks, built with an AI coding assistant. Repository: one Git repository from the course template, release tag v1.0 (PENDING until the author tags it). '
        'Environment: Chromium with Playwright 1.63, Python 3, axe-core 4.10.2, Linux. Every number below comes from a command output that is shown or saved in docs/evidence/. '
        'Items that were not done yet are labelled PENDING (author); limits are labelled LIMITATION.'), body))
    f.append(Paragraph(inline('**Status at the time of this report:** website published on GitHub Pages (2026-12-06); local tests %d of %d pass, accessibility scan 0 violations; independent review done and its findings fixed; six real AI exchanges. **Still to do by the author:** run the tests against the hosted address (the assistant could not reach it), tag v1.0 and give its SHA, submit the form. No teacher checkpoint was held (peer checkpoints only). The tables below say the same.' % (npass, len(tests))), body))

    # T1
    f.append(Paragraph('Task 1: Requirements baseline and Agile plan', h1))
    f += render(read(D + '01_requirements.md').split('\n', 1)[1])
    f.append(Paragraph('Requirements and acceptance criteria (%d FR, %d NFR, %d US, %d AC; source docs/requirements.csv):' % (cnt('FR'), cnt('NFR'), cnt('US'), cnt('AC')), cap))
    f.append(table([['ID', 'Parent', 'Text', 'Prio', 'It.']] + [[r['id'], r['parent'], r['text'], r['priority'], r['iteration']] for r in req]))
    # T2
    f.append(Paragraph('Task 2: Content, privacy and ethics', h1)); f += render(read(D + '02_content_privacy.md').split('\n', 1)[1])
    # T3
    d3 = sections(read(D + '03_design.md'))
    f.append(Paragraph('Task 3: Software design and UML', h1))
    for k in ['Sitemap and wireframes', 'UML diagrams']:
        f += render('## %s\n%s' % (k, d3[k]))
    for n, c in [('sitemap.png', 'Sitemap (sitemap.mmd):'), ('wireframe_desktop.png', 'Low-fidelity wireframe, desktop (wireframe_desktop.svg):'), ('wireframe_mobile.png', 'Low-fidelity wireframe, mobile (wireframe_mobile.svg):'),
                 ('usecases.png', 'Use cases (usecases.mmd):'), ('sequence_language_switch.png', 'Sequence diagram, language switch (sequence_language_switch.mmd):'), ('components.png', 'Component diagram (components.mmd):')]:
        f.append(KeepTogether([Paragraph(c, cap), img(ROOT / 'docs/diagrams' / n, 451, 330)]))
    for k in ['Architecture and page structure', 'Navigation', 'Language switching', 'Storage', 'Design decisions and trade-offs', 'Reused components']:
        f += render('## %s\n%s' % (k, d3[k]))
    # T4
    f.append(Paragraph('Task 4: Vibe-coded implementation', h1)); f += render('## Implementation (vibe-coded)\n' + d3['Implementation (vibe-coded)'])
    f.append(Paragraph('Prompt (exact first prompt, original language Russian; full text in docs/evidence/initial_prompt.md):', cap))
    ip = read('docs/evidence/initial_prompt.md').split('Message:')[1].split('**Note')[0].strip().replace('> ', '')
    f.append(Paragraph(inline(ip.replace('\n', ' ')), body))
    f.append(Paragraph('First usable output, desktop 1280 px, Russian (docs/evidence/t01_ru.png):', cap)); f.append(img(ROOT / 'docs/evidence/t01_ru.png', 300, 520))
    # T5
    f.append(Paragraph('Task 5: Three-language experience', h1)); f += render('## Three-language experience\n' + d3['Three-language experience'])
    f.append(Paragraph('Kazakh, English and mobile Russian renderings (docs/evidence/t02_kk.png, t03_en.png, t05_mobile_ru.png):', cap))
    f.append(Table([[img(ROOT / 'docs/evidence/t02_kk.png', 145, 330), img(ROOT / 'docs/evidence/t03_en.png', 145, 330), img(ROOT / 'docs/evidence/t05_mobile_ru.png', 145, 330)]]))
    # T6
    f.append(Paragraph('Task 6: Testing, security and quality', h1)); f += render(read(D + '04_testing.md').split('\n', 1)[1])
    f.append(Paragraph('Traceability and results (source docs/tests.csv; %d of %d passed):' % (npass, len(tests)), cap))
    f.append(table([['Test', 'AC', 'Category', 'Expected', 'Actual (observed)', 'Result']] + [[t['test_id'], t['ac_id'], t['category'], t['expected'], t['actual'], t['result']] for t in tests]))
    f.append(Spacer(1, 6)); f.append(Paragraph('Test run output (tools/run_tests.py, local):', cap))
    f.append(Table([[Preformatted('\n'.join('%s %-4s %s' % (t['test_id'], t['result'], t['actual'][:92]) for t in tests), ParagraphStyle('t', parent=code, textColor=colors.HexColor('#E6E6E6'), fontSize=6.6, leading=8.4))]],
                   style=[('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#1E1E1E')), ('LEFTPADDING', (0, 0), (-1, -1), 6), ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 6)]))
    f.append(Paragraph('Accessibility scan output (docs/evidence/axe_report.txt):', cap))
    f.append(Table([[Preformatted(read('docs/evidence/axe_report.txt').strip(), ParagraphStyle('t2', parent=code, textColor=colors.HexColor('#E6E6E6'), fontSize=6.6, leading=8.4))]],
                   style=[('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#1E1E1E')), ('LEFTPADDING', (0, 0), (-1, -1), 6), ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 6)]))
    f.append(Paragraph('Mobile menu, 375 px (docs/evidence/t06_menu.png):', cap)); f.append(img(ROOT / 'docs/evidence/t06_menu.png', 160, 320))
    # T7
    f.append(Paragraph('Task 7: AI workflow and agentic review', h1)); f += render(read(D + '05_ai_review.md').split('\n', 1)[1])
    f.append(Paragraph(inline('**AI exchanges** Six real exchanges are saved in `ai/exchange-01.md` to `exchange-06.md` (planning and first build, implementation, testing, debugging, refactoring, independent review). Exchanges 02 to 05 were done in one session after a single instruction of the author, so their prompt is the same; this is stated in each file. LIMITATION: the independent review used the same model family. Full text: 03_AI_Evidence.pdf.'), body))
    # T8
    f.append(Paragraph('Task 8: Deployment, launch and reflection', h1)); f += render(read(D + '06_deployment.md').split('\n', 1)[1])
    f.append(Paragraph('Reflection (docs/07_reflection.md)', cap)); f += render(read(D + '07_reflection.md').split('\n', 1)[1].replace('*Draft prepared', '*Draft prepared'))
    f.append(Paragraph('Supervision checkpoints', cap)); f += render(read(D + '08_checkpoints.md').split('\n', 1)[1])
    build(ROOT / 'submission/01_Report.pdf', f)

def evidence():
    f = []; header(f, '')
    f.append(Paragraph(inline('**AI evidence for TSIS #01.** Tool: Claude (Claude Sonnet 5.5), chat interface and Claude Code session, free use. Exact prompts and complete responses of every exchange are reproduced from `ai/exchange-NN.md`. Exchange 01 is the first build; exchanges 02 to 06 happened on 2026-12-07 in one session; the review (06) was done by a fresh agent. Nothing is invented; see each file for what was not done.'), body))
    f.append(Paragraph('Overview and evaluation', h1))
    rows = [['ID', 'Stage', 'Status', 'Output used', 'Evaluation']]
    ev = {1: 'Useful for speed and structure. Wrong or incomplete in one way: the first version had an untranslated aria-label (B-1). It could not do deployment, user testing or checkpoints. Verified by Playwright, axe-core and probes.',
          2: 'Applied 9 review findings; each change re-run against the suite. One Kazakh wording fix is a judgement, not proven.',
          3: 'Added T-22 to T-25. First version of T-25 gave a false positive on correct Kazakh letters; narrowed and re-run.',
          4: 'Found the real cause (variable name and missing keys) from test output in one step; 10 of 21 tests failed before, all pass after.',
          5: 'Behaviour unchanged (25 of 25 tests, axe 0 violations); readability is a judgement, no test measures it.',
          6: 'Found 5 real defects with commands; one claim (Kazakh wording) was a hypothesis; could not reach external sites. Same model family: independent in context only.'}
    for i in range(1, 7):
        t = read('ai/exchange-0%d.md' % i); st = re.search(r'status: (.*)', t).group(1); sg = re.search(r'stage: (.*)', t).group(1)
        used = t.split('## Output used')[1].split('## Problems')[0].strip()
        rows.append([str(i), sg, st, used[:110] + ('…' if len(used) > 110 else ''), ev.get(i, 'PENDING (author)')])
    f.append(table(rows))
    for i in range(1, 7):
        t = read('ai/exchange-0%d.md' % i); fm = re.search(r'---\n(.*?)\n---', t, re.S).group(1)
        meta = dict(l.split(':', 1) for l in fm.split('\n') if ':' in l)
        f.append(Paragraph('Exchange %d: %s' % (i, meta['stage'].strip()), h1))
        f.append(table([['Tool', 'Model', 'Date', 'Status'], [meta['tool'].strip() or 'PENDING (author)', meta['model'].strip() or 'PENDING (author)', meta['date'].strip() or 'PENDING (author)', meta['status'].strip()]]))
        f.append(Spacer(1, 5))
        for part in re.split(r'^## ', t.split('---', 2)[2], flags=re.M)[1:]:
            title, _, b = part.partition('\n'); b = b.strip()
            f.append(Paragraph(title, cap))
            if title.startswith(('Exact prompt', 'Complete response')) and len(b) > 200:
                f.append(Preformatted(b.replace('\t', ' '), ParagraphStyle('p', parent=code, fontName='C', fontSize=9, leading=11.2)))
            else: f.append(Paragraph(inline(b.replace('\n', '<br/>')) if False else inline(b).replace('\n', '<br/>'), body))
    build(ROOT / 'submission/03_AI_Evidence.pdf', f)

if __name__ == '__main__':
    report(); evidence(); print('built submission/01_Report.pdf and 03_AI_Evidence.pdf')
