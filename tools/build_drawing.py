#!/usr/bin/env python3
"""Engineering Drawing (Civil) (id draw-civil): one practice question from the given plan (Fig-1) with its solution page.
Writes assets/questions_draw.js, lessons/draw-civil/section-bb/section_BB.svg + lesson.html and patches ONLY the draw-civil entries of assets/catalog.js.
Run from the repo root:  python3 tools/build_drawing.py   (safe to re-run; if tools/build_catalog.py is run, run this again afterwards)
PNG/PDF of the drawing are kept next to the SVG (made once with headless Chromium)."""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LD = os.path.join(ROOT, 'lessons', 'draw-civil', 'section-bb')
os.makedirs(LD, exist_ok=True)
subprocess.check_call([sys.executable, os.path.join(ROOT, 'tools', 'draw_section_bb.py'), os.path.join(LD, 'section_BB.svg')])

FIGS = ('<div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:8px">'
        '<figure style="margin:0;flex:1 1 300px"><img src="../../assets/figs/plan_gf.jpg" alt="Ground floor plan" style="width:100%%;border:1px solid #444"><figcaption style="font-size:14px;text-align:center">Ground floor plan (Fig-1)</figcaption></figure>'
        '<figure style="margin:0;flex:1 1 300px"><img src="../../assets/figs/plan_ff.jpg" alt="1st floor plan" style="width:100%%;border:1px solid #444"><figcaption style="font-size:14px;text-align:center">1st floor plan (Fig-1)</figcaption></figure></div>')
QTEXT = ('Fig-1 shows the Ground Floor Plan and the 1st Floor Plan of a two-storey residential building. '
         'Draw the section along the line B-B, showing the foundation, walls, floors, roof, parapet and levels. Assume any missing data reasonably.')
html = '<div class="exr"><div class="exb"><b class="exl">1.</b>%s%s</div></div>' % (QTEXT, FIGS % ())
open(os.path.join(ROOT, 'assets', 'questions_draw.js'), 'w', encoding='utf-8', newline='').write(
    'window.AMIEQ=window.AMIEQ||{};window.AMIEQ["draw-civil"]=' + json.dumps({'plan1': {'Q1': [0, html]}}, ensure_ascii=False) + ';\n')


LESSON = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Section B-B of a two-storey plan | AMIE Visual Learning</title>
<style>
:root{--ink:#1b1a17;--paper:#fbf7ef;--line:#cdbfa6;--acc:#8a3b12;--soft:#f1e6d2}
@media (prefers-color-scheme:dark){:root{--ink:#ece6da;--paper:#1c1a17;--line:#4a4338;--acc:#f0a46e;--soft:#2a261f}}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.6 Georgia,"Times New Roman",serif}
main{max-width:1000px;margin:0 auto;padding:18px 16px 60px}
a{color:var(--acc)}nav{font:14px system-ui,sans-serif;margin-bottom:10px}
h1{font-size:26px;margin:6px 0 4px}h2{font-size:20px;margin:30px 0 8px;border-bottom:1px solid var(--line);padding-bottom:4px}
.q{border:1px solid var(--line);background:var(--soft);padding:12px 14px;border-radius:6px}
ol.steps{padding-left:22px}ol.steps li{margin:0 0 10px}
table{border-collapse:collapse;margin:8px 0;font-size:16px}th,td{border:1px solid var(--line);padding:3px 10px;text-align:center}
.draw{overflow-x:auto;border:1px solid var(--line);background:#fff;border-radius:4px}.draw img{display:block;min-width:900px;width:100%}
.btns a{display:inline-block;margin:8px 8px 0 0;padding:6px 12px;border-radius:8px;background:#e29a6b;color:#1a1005;font:700 14px system-ui,sans-serif;text-decoration:none}
.note{font:14px/1.5 system-ui,sans-serif;color:inherit;opacity:.85}
</style></head><body><main>
<nav><a href="../../../index.html">Home</a> &rsaquo; <a href="../../../subjects/draw-civil/index.html#paper=plan1">Engineering Drawing (Civil)</a> &rsaquo; Section B-B</nav>
<h1>Section B-B of a two-storey building plan</h1>
<div class="q"><b>1.</b> """ + QTEXT + """</div>
<h2>Answer</h2>
<p>Section B-B is a vertical cut across the width of the house. It passes through Drawing cum Dining and Guest Bed on the ground floor, Bed-2 and Master Bed on the 1st floor, and the passage with the stair in the middle. Follow the steps below to draw it.</p>
<ol class="steps">
<li><b>Find the cut line.</b> B-B is the horizontal line marked with a circle at both ends on both plans. Everything the line touches is cut; everything else is only seen beyond it.</li>
<li><b>Read the widths along the line, left to right.</b> The same widths repeat on both floors, so the walls stack one above the other.
<table><tr><th>Part</th><th>Width</th></tr>
<tr><td>Left wall</td><td>10&quot;</td></tr><tr><td>Drawing cum Dining / Bed-2</td><td>12'-6&quot;</td></tr><tr><td>Wall</td><td>10&quot;</td></tr>
<tr><td>Passage with stair</td><td>7'-11&quot;</td></tr><tr><td>Wall</td><td>10&quot;</td></tr><tr><td>Guest Bed / Master Bed</td><td>13'-4&quot;</td></tr>
<tr><td>Right wall</td><td>10&quot;</td></tr><tr><th>Total</th><th>37'-1&quot;</th></tr></table>
Check: 12'-6&quot; + 7'-11&quot; + 13'-4&quot; = 33'-9&quot;, and four walls of 10&quot; add 3'-4&quot;, so 33'-9&quot; + 3'-4&quot; = 37'-1&quot;.</li>
<li><b>Check the openings.</b> B-B passes through no door or window on either floor, so every wall is drawn as solid masonry.</li>
<li><b>Fix the levels.</b> Take the ground floor level as &plusmn;0'-0&quot;. Floor to floor is 10'-0&quot;, so the 1st floor is +10'-0&quot; and the roof slab is +20'-0&quot;. The plinth is 1'-6&quot; above ground, so ground level is -1'-6&quot;.</li>
<li><b>Draw from the bottom up.</b> Footing and PCC bed, brick foundation wall, plinth beam, ground floor walls, 5&quot; slab with 10&quot;x18&quot; beams over the walls, 1st floor walls, roof slab, then the 3'-0&quot; parapet.</li>
<li><b>Hatch what is cut.</b> Brick masonry, RCC, PCC, sand filling and earth each get their own hatch, with a key in the title block.</li>
<li><b>Dimension and label.</b> Put the width chain and overall width at the top, the 10'-0&quot; storey heights and 3'-0&quot; parapet on the right, level marks beside them, and the room names inside the rooms.</li>
</ol>
<h2>Section B-B</h2>
<div class="draw"><img src="section_BB.svg" alt="Section B-B of the two-storey building"></div>
<p class="btns"><a href="section_BB.png" download>Download PNG</a><a href="section_BB.pdf" download>Download PDF</a><a href="section_BB.svg" download>Download SVG</a></p>
<h2>Assumptions</h2>
<p class="note">The plan does not give these values, so they are assumed. Change them if your question or class notes say otherwise: walls 10&quot; brick; RCC slabs 5&quot; thick; beams 10&quot;x18&quot; over the walls (size taken from the note on the plan); floor to floor 10'-0&quot;; plinth 1'-6&quot; above ground; parapet 5&quot; thick and 3'-0&quot; high; strip footing 3'-0&quot; wide x 12&quot; thick, 3'-0&quot; below ground level; plinth beam 10&quot;x12&quot;. The stair flight in the passage runs at right angles to the cut and is not drawn.</p>
</main></body></html>
"""
open(os.path.join(LD, 'lesson.html'), 'w', encoding='utf-8', newline='').write(LESSON)

path = os.path.join(ROOT, 'assets', 'catalog.js')
s = open(path, encoding='utf-8', newline='').read()
a, b = s.index('{'), s.rindex('}') + 1
head, tail, d = s[:a], s[b:], json.loads(s[a:b])
d['subjects']['draw-civil'].update(status='live', href='subjects/draw-civil/index.html',
    blurb='Plans, sections and elevations drawn step by step from a given building plan.')
d['draw-civil'] = dict(
    papers=[dict(id='plan1', short='Plan Fig-1', label='Given plan (Fig-1)',
                 info='Practice question made from a two-storey house plan (not an AMIE paper) \u00b7 Section B-B', parts={'1': '-'})],
    topics=['Sections from a building plan'],
    lessons=[dict(folder='section-bb', title='Section B-B of a two-storey building plan', topic='Sections from a building plan', qs=[['plan1', 'Q1', 0]])])
open(path, 'w', encoding='utf-8', newline='').write(head + json.dumps(d, ensure_ascii=False) + tail)
print('draw-civil: 1 practice question, 1 solution page')
