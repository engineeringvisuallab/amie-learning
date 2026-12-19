#!/usr/bin/env python3
"""Year-wise question + full-solution PDFs with a tilted, scattered watermark.
Run from repo root:  python3 tools/build_pdfs.py [subject] [paper]
Needs: playwright (chromium), pypdf, reportlab.  Output: pdf/<subject>/<paper>.pdf
Figures for exam answers live in tools/exam_figures.py (FIG[(subject, folder)] = [(svg, caption), ...]).
Lessons that already draw their figures inside the answer script (Strength of Materials) need no entry there."""
import json, os, re, sys, io, random, html, glob
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas as rl
from reportlab.lib.pagesizes import A4

sys.path.insert(0, os.path.dirname(__file__))
try:
    from exam_figures import FIG
except Exception as e:
    print('no figures:', e)
    FIG = {}

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
MARK = 'AMIE Learning with Ayatullah'
TIP = 'To score good marks in the exam, you must practise a lot, at least 5 times.'
DEV_URL = 'https://engineeringvisuallab.github.io/evlab/engineers/ayatullah-imani'


def load_js(path, start):
    s = open(path, encoding='utf8').read()
    return json.loads(s[s.index(start) + len(start):].rstrip().rstrip(';'))


def catalog():
    return load_js(ROOT + '/assets/catalog.js', 'window.AMIE = ')


def questions():
    Q = load_js(ROOT + '/assets/questions.js', 'window.AMIEQ=')
    s = open(ROOT + '/assets/questions_chem.js', encoding='utf8').read()
    Q['chem'] = json.loads(s[s.index('window.AMIEQ.chem=') + 18:].rstrip().rstrip(';'))
    return Q


CSS = r"""
@page{size:A4;margin:16mm 15mm 18mm 15mm}
*{box-sizing:border-box}
body{font:12.2pt/1.55 'Times New Roman',Georgia,serif;color:#111;margin:0}
.cover{height:240mm;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;page-break-after:always}
.cover h1{font-size:30pt;margin:0 0 6mm}.cover h2{font-size:17pt;font-weight:normal;margin:0 0 4mm}.cover p{font-size:11pt;color:#444;max-width:130mm}
.toc{page-break-after:always}.toc h2{border-bottom:1.5px solid #111;padding-bottom:2mm}
.toc table{width:100%;border-collapse:collapse;font-size:11pt}.toc td{padding:1.2mm 2mm;border-bottom:1px dotted #999}
.q{page-break-before:always}
.q:first-of-type{page-break-before:auto}
.qh{display:flex;justify-content:space-between;border-bottom:1.5px solid #111;padding-bottom:1.5mm;margin-bottom:3mm;font-weight:bold;font-size:13pt}
.qt{margin:0 0 5mm;padding:3mm 4mm;border:1px solid #888;border-radius:2mm;background:#fafafa}
.qt .l{font:bold 9pt sans-serif;color:#555;text-transform:uppercase;letter-spacing:.06em}
.ans{border-left:1.6px solid #d33;padding-left:5mm;margin-left:1mm}
.ln{margin:1.6mm 0;break-inside:avoid-page}
.ttl{font-weight:bold;text-decoration:underline;text-align:center;margin-bottom:2mm}
.eq{text-align:center;position:relative;padding:1mm 12mm;break-inside:avoid}
.eq .no{position:absolute;right:0;top:50%;transform:translateY(-50%)}
.fr{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;margin:0 1px;line-height:1.2}
.fr>span:first-child{border-bottom:1px solid currentColor;padding:0 2px}
.box{display:inline-block;border:1.6px solid #111;padding:1.5mm 3mm;margin-top:1mm}
.det{display:inline-grid;grid-template-columns:repeat(3,auto);gap:0 8px;border-left:1.5px solid #111;border-right:1.5px solid #111;padding:0 5px;vertical-align:middle;text-align:center}
.fig{break-inside:avoid;text-align:center;margin:3mm 0;padding:2mm 0}
.fig svg{max-width:100%;height:auto;max-height:95mm}
.fig .cap{font:italic 10pt serif;margin-top:1mm}
.ol{margin:0;padding-left:6mm}.ol li{margin:1.2mm 0}
.pend{font:italic 10.5pt sans-serif;color:#555;margin-top:3mm}
svg.khata{width:100%;max-width:340px;display:block;margin:2mm auto;fill:none;stroke:#111;stroke-width:1.4}
svg.khata text{fill:#111;stroke:none;font:10px sans-serif}
"""


def fig_html(sub, folder):
    out = ''
    for i, f in enumerate(FIG.get((sub, folder), []), 1):
        svg, cap = f if isinstance(f, tuple) else (f, '')
        out += f'<div class="fig">{svg}<div class="cap">Fig. {i}{": " + cap if cap else ""}</div></div>'
    return out


def sol_html(sub, folder, sol):
    parts = []
    figs = fig_html(sub, folder)
    for gi, g in enumerate(sol):
        for ln in g:
            parts.append(f'<div class="ln">{ln}</div>')
        if gi == 0 and figs:
            parts.append(figs)
            figs = ''
    if figs:
        parts.append(figs)
    return '<div class="ans">' + ''.join(parts) + '</div>'


def build_html(sub, paper, cat, Q, sols):
    S = cat['subjects'][sub]
    M = cat[sub]
    P = [p for p in M['papers'] if p['id'] == paper][0]
    by = {}
    for l in M['lessons']:
        for p, k, mk in l['qs']:
            by[(p, k)] = (l, mk)
    qd = (Q.get(sub) or {}).get(paper, {})
    parts_cfg = P.get('parts') or M.get('parts')
    keys = []
    if parts_cfg and paper != 'book':
        for n, ps in parts_cfg.items():
            for s in ps:
                keys.append('Q' + n if s == '-' else f'Q{n}({s})')
    else:
        keys = list(qd.keys())
    for (p, k) in by:
        if p == paper and k not in keys:
            keys.append(k)
    rows, body = [], []
    n_full = 0
    for k in keys:
        hit = by.get((paper, k))
        q = qd.get(k)
        marks = hit[1] if hit else (q[0] if q else '')
        if not hit and not q:
            continue
        status = 'Full solution' if hit else ('Short outline' if q and len(q) > 2 and q[2] else 'Question only')
        if hit:
            n_full += 1
        label = html.escape(hit[0]['title']) if hit else (re.sub('<[^>]+>', '', q[1])[:70] + '\u2026' if q else '')
        rows.append(f'<tr><td><b>{k}</b></td><td>{label}</td><td>{marks} marks</td><td>{status}</td></tr>')
        b = f'<section class="q"><div class="qh"><span>Question {k}</span><span>[{marks} marks]</span></div>'
        if q:
            b += f'<div class="qt"><div class="l">Question</div>{q[1]}</div>'
        elif hit:
            b += f'<div class="qt"><div class="l">Topic</div>{html.escape(hit[0]["title"])}</div>'
        if hit:
            sol = sols[sub + '/' + hit[0]['folder']]
            b += sol_html(sub, hit[0]['folder'], sol)
        elif q and len(q) > 2 and q[2]:
            b += '<div class="ans"><div class="ttl">Ans. to the Q. No. ' + k[1:] + '</div><ol class="ol">' + ''.join(f'<li>{x}</li>' for x in q[2]) + '</ol></div>'
            b += '<div class="pend">Short outline only. The full exam-style solution with figure is not yet written for this question.</div>'
        else:
            b += '<div class="pend">Solution not yet written.</div>'
        body.append(b + '</section>')
    cover = (f'<div class="cover"><h1>AMIE {html.escape(S["name"])}</h1><h2>{html.escape(P["label"])}: questions with solutions</h2>'
             f'<p>Every solution is written the way it should be written in the exam answer script, with the figures drawn as in the script.</p>'
             f'<p><b>{n_full}</b> of {len(rows)} questions have a full solution in this file.</p>'
             f'<p><b>{TIP}</b></p><p><i>{MARK}</i><br>Developed by <b>AYATULLAH</b><br><span style="font-size:9pt">{DEV_URL}</span></p></div>')
    toc = '<div class="toc"><h2>Contents</h2><table>' + ''.join(rows) + '</table></div>'
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{cover}{toc}{"".join(body)}</body></html>'


def watermark(pdf_bytes):
    """Two small tilted (45 degree) marks per page, at positions that differ from page to page."""
    r = PdfReader(io.BytesIO(pdf_bytes))
    w = PdfWriter()
    W, H = A4
    SETS = [[(.24, .80), (.72, .30)], [(.70, .76), (.28, .26)], [(.50, .56), (.20, .86)], [(.78, .58), (.30, .20)],
            [(.27, .62), (.74, .16)], [(.62, .84), (.22, .38)], [(.40, .22), (.76, .70)], [(.20, .50), (.66, .28)]]
    for i, pg in enumerate(r.pages):
        buf = io.BytesIO()
        c = rl.Canvas(buf, pagesize=(W, H))
        c.setFillColorRGB(.45, .45, .5)
        c.setFillAlpha(.16)
        rnd = random.Random(i * 7919 + 13)
        for (fx, fy) in SETS[(i * 3 + 1) % len(SETS)]:
            x = W * fx + rnd.uniform(-14, 14)
            y = H * fy + rnd.uniform(-14, 14)
            c.saveState()
            c.translate(x, y)
            c.rotate(45)
            c.setFont('Helvetica-BoldOblique', 21)
            c.drawCentredString(0, 0, MARK)
            c.restoreState()
        c.save()
        buf.seek(0)
        pg.merge_page(PdfReader(buf).pages[0])
        w.add_page(pg)
    w.add_metadata({'/Title': MARK, '/Author': 'AYATULLAH'})
    o = io.BytesIO()
    w.write(o)
    return o.getvalue()


def extract_solutions(b):
    sols = {}
    for f in sorted(glob.glob(ROOT + '/lessons/*/*/lesson.html')):
        sub, fold = f.split('/')[-3:-1]
        pg = b.new_page()
        pg.goto('file://' + f)
        sols[sub + '/' + fold] = pg.evaluate("()=>SOL.map(g=>g.map(x=>String(x)))")
        pg.close()
    return sols


def main():
    cat = catalog()
    Q = questions()
    want_sub = sys.argv[1] if len(sys.argv) > 1 else None
    want_paper = sys.argv[2] if len(sys.argv) > 2 else None
    with sync_playwright() as p:
        b = p.chromium.launch()
        sols = extract_solutions(b)
        for sub in ['math1', 'bfm', 'som', 'chem']:
            if want_sub and sub != want_sub:
                continue
            for P in cat[sub]['papers']:
                if want_paper and P['id'] != want_paper:
                    continue
                h = build_html(sub, P['id'], cat, Q, sols)
                pg = b.new_page()
                pg.set_content(h)
                foot = ('<div style="font:8pt sans-serif;width:100%;text-align:center;color:#555"><div style="font-weight:bold;color:#222;margin-bottom:1mm">'+TIP+'</div>'
                        f'AMIE Learning with Ayatullah &middot; {cat["subjects"][sub]["name"]} &middot; {P["label"]} &middot; Developed by AYATULLAH &middot; page <span class="pageNumber"></span> of <span class="totalPages"></span></div>')
                pdf = pg.pdf(format='A4', print_background=True, display_header_footer=True, header_template='<div></div>', footer_template=foot,
                             margin={'top': '16mm', 'bottom': '18mm', 'left': '15mm', 'right': '15mm'})
                pg.close()
                os.makedirs(f'{ROOT}/pdf/{sub}', exist_ok=True)
                open(f'{ROOT}/pdf/{sub}/{P["id"]}.pdf', 'wb').write(watermark(pdf))
                print('wrote', sub, P['id'])
        b.close()


if __name__ == '__main__':
    main()
