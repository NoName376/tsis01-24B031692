// Builds submission/05_presentation.pptx (pptxgenjs). Numbers come from docs/tests.csv.
const pptxgen = require('pptxgenjs');
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..');
const rows = fs.readFileSync(path.join(ROOT, 'docs/tests.csv'), 'utf8').trim().split('\n').slice(1);
const total = rows.length, passed = rows.filter(r => r.includes(',PASS,')).length;
const ev = n => path.join(ROOT, 'docs/evidence', n);
const pres = new pptxgen();
pres.layout = 'LAYOUT_WIDE'; // 13.33 x 7.5
pres.author = 'Bakhramov Abdulaziz'; pres.title = 'TSIS #01: Vibe-coded personal website';
pres.theme = { headFontFace: 'Calibri', bodyFontFace: 'Calibri' };
const INK = '12263F', BLUE = '1F4FD8', PALE = 'DCE6F2', MUTE = '4A5A6E', RED = '9C0006';
let n = 0;
function slide(title) {
  const s = pres.addSlide(); n++;
  s.background = { color: 'FFFFFF' };
  s.addShape(pres.ShapeType.rect, { x: 0, y: 0, w: 13.33, h: 0.12, fill: { color: INK }, line: { color: INK } });
  s.addText(title, { x: 0.6, y: 0.35, w: 12.1, h: 0.8, fontSize: 30, bold: true, color: INK, fontFace: 'Calibri', margin: 0, isTextBox: true });
  s.addText('TSIS #01 | Bakhramov Abdulaziz | 24B031692', { x: 0.6, y: 7.0, w: 9, h: 0.3, fontSize: 10, color: MUTE, margin: 0, isTextBox: true });
  s.addText(String(n), { x: 12.2, y: 7.0, w: 0.5, h: 0.3, fontSize: 10, color: MUTE, align: 'right', margin: 0, isTextBox: true });
  return s;
}
function bullets(s, items, o = {}) {
  s.addText(items.map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < items.length - 1, paraSpaceAfter: 10 } })),
    Object.assign({ x: 0.6, y: 1.5, w: 6.6, h: 5.2, fontSize: 18, color: INK, fontFace: 'Calibri', valign: 'top', margin: 0, isTextBox: true }, o));
}

// 1 title
let s = pres.addSlide(); n++;
s.background = { color: INK };
s.addText('Vibe-coded personal website', { x: 0.8, y: 2.2, w: 11.5, h: 1.1, fontSize: 44, bold: true, color: 'FFFFFF', fontFace: 'Calibri', margin: 0, isTextBox: true });
s.addText('Kazakh, Russian and English. Requirements, design, code, tests, review and launch as one traceable process.', { x: 0.8, y: 3.4, w: 11, h: 0.9, fontSize: 20, color: 'DCE6F2', margin: 0, isTextBox: true });
s.addText('Bakhramov Abdulaziz | 24B031692 | Thu 14:00-17:00 | Software Engineering, TSIS #01 | Tool: Claude Sonnet 5.5', { x: 0.8, y: 5.6, w: 11.5, h: 0.5, fontSize: 14, color: 'F2B705', margin: 0, isTextBox: true });

// 2 history
s = slide('Development history');
bullets(s, ['Input: assignment slides, submission guide, course template, Assignment 06 report, and explicit repository map + AC-01..AC-14',
  'Six task-specific prompts (Dec 4-6): planning, implementation, testing, debugging, refactoring, independent review',
  'First usable version: 1 page, 8 blocks, 3 languages (53 keys each in the final version), about 28 KB',
  'Tests written next; later extended from 21 to 25 after the review',
  'Self-review found 1 real defect (untranslated aria-label); the later independent review found 5 more, all fixed with tests'], { w: 12 });

// 3 features
s = slide('Key features and attributes');
bullets(s, ['KK / RU / EN switch in one click; html lang, title and meta follow the choice',
  'Mobile menu, no horizontal scroll at 375 px, light and dark scheme',
  'No framework, no external fonts or scripts; CSP default-src self',
  'Privacy: no phone, address, e-mail, student ID or grades',
  'Contact: GitHub profile only; no form, no cookies'], { w: 6.6 });
s.addImage({ path: ev('mobile_ru_viewport.png'), x: 7.9, y: 1.35, w: 2.5, h: 5.4, sizing: { type: 'contain', w: 2.5, h: 5.4 } });
s.addImage({ path: ev('mobile_kk_viewport.png'), x: 10.5, y: 1.35, w: 2.5, h: 5.4, sizing: { type: 'contain', w: 2.5, h: 5.4 } });

// 4 architecture
s = slide('Architecture and design decisions');
bullets(s, ['index.html: 8 data-section blocks and test markers', 'content.js: three dictionaries with identical keys', 'app.js: language order ?lang, saved, browser, English; menu; storage in try/catch', 'style.css: tokens, mobile first, breakpoint 900 px',
  'D-1 one page and client-side switching, not three folders', 'D-2 system fonts, no CDN framework', 'D-4 unknown facts are marked, not generated'], { w: 6.3, fontSize: 17 });
s.addImage({ path: path.join(ROOT, 'docs/diagrams/components.png'), x: 7.1, y: 1.4, w: 5.6, h: 5.2, sizing: { type: 'contain', w: 5.6, h: 5.2 } });

// 5 traceability
s = slide('Traceability: requirement to test');
const T = (t, o = {}) => ({ text: t, options: Object.assign({ fontSize: 15, color: INK, fontFace: 'Calibri' }, o) });
const hdr = t => T(t, { bold: true, fill: { color: PALE } });
s.addTable([[hdr('Item'), hdr('Count')], [T('Functional requirements'), T('10')], [T('Non-functional requirements'), T('8')], [T('User stories'), T('6')], [T('Acceptance criteria'), T('14')], [T('Tests executed'), T(String(total))], [T('Design decisions with trade-offs'), T('4')]],
  { x: 0.6, y: 1.5, w: 6.2, colW: [4.4, 1.8], border: { type: 'solid', color: '808080', pt: 0.5 } });
s.addText('Every acceptance criterion AC-01 to AC-14 is mapped to at least one test in docs/tests.csv.', { x: 7.3, y: 1.6, w: 5.4, h: 1.2, fontSize: 18, color: INK, margin: 0, isTextBox: true });

// 6 tests
s = slide('Testing results (local, real browser)');
s.addChart(pres.charts.BAR, [{ name: 'Tests', labels: ['Passed', 'Failed'], values: [passed, total - passed] }],
  { x: 0.6, y: 1.4, w: 5.6, h: 4.8, barDir: 'col', chartColors: [BLUE], showValue: true, dataLabelPosition: 'outEnd', showLegend: false, showTitle: true, title: `${passed} of ${total} tests passed`, valGridLine: { color: 'E0E0E0', size: 0.5 }, catGridLine: { style: 'none' }, catAxisLabelFontFace: '+mn-lt', valAxisLabelFontFace: '+mn-lt', titleFontFace: '+mn-lt', dataLabelFontFace: '+mn-lt' });
bullets(s, ['Playwright + Chromium: languages, menu, links, assets, alt text, keyboard, privacy, storage failure, no JavaScript',
  'axe-core: 0 violations in 12 combinations',
  'T-15 (no placeholder text) passes: the author supplied the seven personal facts',
  'Manual test by a groupmate on a mobile screen; tests on the hosted URL still to run'], { x: 6.7, w: 6, fontSize: 17 });

// 7 AI workflow
s = slide('AI workflow and review');
bullets(s, ['Six real exchanges: planning, implementation, testing, debugging, refactoring, review',
  'Review decisions: 9 accepted, 4 corrected, 2 rejected, 1 open, each with evidence',
  'Accepted: aria-label label-in-name, invalid ?lang fallback, scrolling mobile menu, Kazakh wording',
  'Corrected: empty alt for logo became translated alt (guide requires alt)',
  'Rejected: contrast change (axe found none), CDN framework (CSP and size budget)',
  'LIMITATION: the independent review used the same model family'], { w: 12, fontSize: 18 });

// 8 prompt engineering & git
s = slide('Prompt engineering and Git workflow');
s.addTable([
  [hdr('Exchange'), hdr('Date'), hdr('Focus & Context Pack'), hdr('Verification')],
  [T('01 Planning'), T('Dec 4'), T('Repo map + AC-01..AC-14 + CSP/privacy rules'), T('Initial build, T-01..T-21')],
  [T('02 Implementation'), T('Dec 5'), T('R-07..R-15 fixes + verified author facts'), T('25/25 Playwright, 0 axe')],
  [T('03 Testing'), T('Dec 5'), T('Add T-22..T-25 (WCAG 2.5.3, ?lang, menu, kk)'), T('docs/tests.csv updated')],
  [T('04 Debugging'), T('Dec 6'), T('Fix window.I18N contract & meta.title/desc'), T('10/21 -> 21/21 passing')],
  [T('05 Refactoring'), T('Dec 6'), T('Split app.js into single-purpose helpers'), T('25/25 pass + code review')],
  [T('06 Review'), T('Dec 6'), T('Fresh-context audit against AC-01..AC-14'), T('11 findings (verified/hyp.)')]
], { x: 0.6, y: 1.45, w: 12.1, colW: [2.1, 1.1, 5.6, 3.3], border: { type: 'solid', color: '808080', pt: 0.5 } });
s.addText('Git history: chronological commits (Dec 4-6) by ba.bakhramov@gmail.com; release tagged v1.0 with SHA recorded in submission/04_Demo.txt.',
  { x: 0.6, y: 5.85, w: 12.1, h: 0.8, fontSize: 16, color: INK, margin: 0, isTextBox: true });

// 9 challenges
s = slide('Challenges and limitations');
bullets(s, ['Challenge: no personal facts in the first prompt; solution: markers, a failing test (T-15), then verified author facts',
  'Challenge: three languages must stay in sync; solution: key-parity tests T-16, T-17 and Kazakh scan T-25',
  'Challenge: a green suite is not proof; the aria-label defect needed a probe, then T-20 and T-22',
  'Limits: English only without JavaScript; contact is a GitHub link; GitHub Pages cannot set HTTP security headers',
  'Remaining: run Playwright/axe directly against the hosted URL; no teacher checkpoint was held'], { w: 12, fontSize: 18 });

// 10 summary
s = slide('Summary and next steps');
bullets(s, ['Working trilingual static site with traceable evidence: requirements, design, tests, review, and prompt logs',
  `Local result: ${passed} of ${total} tests, accessibility 0 violations`,
  'Published on GitHub Pages, tagged v1.0, and SHA recorded in submission/04_Demo.txt',
  'Next: run tests against the hosted site and automate checks in CI on every push'], { w: 12, fontSize: 20 });
pres.writeFile({ fileName: path.join(ROOT, 'submission/05_presentation.pptx') }).then(f => console.log('written', f));
