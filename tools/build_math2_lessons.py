#!/usr/bin/env python3
"""Builds the Mathematics-II lessons (one folder each under lessons/math2/) from tools/lesson_template.html.
Run from the repository root:  python3 tools/build_math2_lessons.py && python3 tools/build_math2.py
Same idea as tools/build_physics_lessons.py: each lesson = data (SOL exam-script lines, N narration, T step titles) + draw() code.
The printed question (exactly as in the exam, marks at the right) is put above the solution. Pointer targets: tools/math2_pointers.py."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import add_ui
from math2_pointers import PTR_M2
from math2_data import LESSONS as PL, Q as PQ, PAPERS as PP
SHORT = {x['id']: x['short'] for x in PP}

TPL = open(os.path.join(ROOT, 'tools', 'lesson_template.html'), newline='', encoding='utf-8').read()
SUBJ, SUBJ_NAME = 'math2', 'Mathematics-II'
HEAD = "const ink=css('--ink'),mute=css('--mute'),wire=css('--wire'),good=css('--good'),red=css('--red'),line=css('--line');c.clearRect(0,0,520,520);\n"
HELP = r'''const t=performance.now()/1000,cd=css('--card');
const Tx=(s,x,y,col,sz,b)=>{c.fillStyle=col;c.font=(b?'bold ':'')+(sz||12)+'px system-ui,sans-serif';c.fillText(s,x,y)};
const Ln=(x0,y0,x1,y1,col,w,dash)=>{c.strokeStyle=col;c.lineWidth=w||1.5;c.setLineDash(dash?[5,4]:[]);c.beginPath();c.moveTo(x0,y0);c.lineTo(x1,y1);c.stroke();c.setLineDash([])};
const Dt=(x,y,col,r)=>{c.fillStyle=col;c.beginPath();c.arc(x,y,r||5,0,7);c.fill()};
const Bx=(x,y,w,h,col,a)=>{c.globalAlpha=a==null?.5:a;c.fillStyle=col;c.fillRect(x,y,w,h);c.globalAlpha=1;c.strokeStyle=col;c.lineWidth=2;c.strokeRect(x,y,w,h)};
const Cr=(x,y,r,col,w,fill)=>{c.beginPath();c.arc(x,y,r,0,7);if(fill){c.globalAlpha=.25;c.fillStyle=col;c.fill();c.globalAlpha=1}c.strokeStyle=col;c.lineWidth=w||2;c.stroke()};
const Pl=(fn,a,b,X,Y,col,w,dash)=>{c.strokeStyle=col;c.lineWidth=w||3;c.setLineDash(dash?[6,5]:[]);c.beginPath();let on=false;for(let i=0;i<=240;i++){const v=a+(b-a)*i/240,y=fn(v);if(!isFinite(y)){on=false;continue}on?c.lineTo(X(v),Y(y)):c.moveTo(X(v),Y(y));on=true}c.stroke();c.setLineDash([])};
const tri=v=>{v=v%2;if(v<0)v+=2;return v<1?v:2-v};
const AR=(x0,y0,x1,y1,col,w)=>{Ln(x0,y0,x1,y1,col,w||3);const a=Math.atan2(y1-y0,x1-x0);c.fillStyle=col;c.beginPath();c.moveTo(x1,y1);c.lineTo(x1-10*Math.cos(a-.4),y1-10*Math.sin(a-.4));c.lineTo(x1-10*Math.cos(a+.4),y1-10*Math.sin(a+.4));c.closePath();c.fill()};
'''
L = []
def lesson(**k): L.append(k)

import glob
for _f in sorted(glob.glob(os.path.join(ROOT, 'tools', 'math2_lessons_*.py'))):
    exec(compile(open(_f, encoding='utf-8').read(), _f, 'exec'))
# ================================================================ assemble
def build(k):
    s = TPL
    s = s.replace('../../../subjects/math1/index.html', '../../../subjects/%s/index.html' % SUBJ).replace('&larr; Mathematics-I lessons', '&larr; %s lessons' % SUBJ_NAME)
    s = s.replace('{{TITLE}}', k['title']).replace('{{META}}', k['meta'].replace('"', "'"))
    s = s.replace('{{TAGMARKS}}', '%s &middot; %s' % (k['tag'], k['marks']))
    s = s.replace('{{TOPLINE}}', '%s &middot; %s &middot; %s' % (SUBJ_NAME, k['topic'].replace('&', '&amp;'), k['tag']))
    s = s.replace('{{H1}}', k['h1']).replace('{{REAL}}', k['real']).replace('{{HINT}}', k['hint']).replace('{{ARIA}}', k['aria'])
    s = s.replace('{{DATA}}', k['data']).replace('{{DRAW}}', 'function draw(){' + HEAD + k['draw'] + '}\n')
    # the printed question, exactly as in the exam paper, one card per paper
    papers = []
    for f, _, _, qs in PL:
        if f != k['folder']: continue
        for p, kk, m in qs:
            if p not in papers: papers.append(p)
    css = "<style>.exq{font-family:'Times New Roman',Times,serif;font-size:17px;line-height:2.1}.exq .exr{display:flex;justify-content:space-between;gap:18px;align-items:flex-start}.exq .exb{flex:1}.exq .exl{display:inline-block;min-width:2.4em}.exq .exs{display:flex;justify-content:space-between;gap:18px;margin:4px 0 0 2.4em}.exq .exm{font-weight:700;white-space:nowrap}.kt{border-collapse:collapse;font-size:15px;line-height:1.5;margin:6px 0}.kt td,.kt th{border:1px solid var(--line);padding:4px 8px;text-align:left;vertical-align:top}</style>"
    cards = css
    for p in papers:
        keys = [kk for f, _, _, qs in PL if f == k['folder'] for pp, kk, m in qs if pp == p]
        tot = sum(PQ[p][kk][0] for kk in keys)
        qn = keys[0][1]
        cards += '<div class="card exq" style="margin:12px 0"><span class="tag" style="font-family:system-ui,sans-serif">Question &middot; AMIE %s Q. No. %s &middot; %d marks</span>%s</div>' % (SHORT[p], qn, tot, ''.join(PQ[p][kk][1] for kk in keys))
    s = s.replace('</h1>', '</h1>\n<!--examq-->' + cards + '<!--/examq-->', 1)
    assert '{{' not in s, k['folder']
    d = os.path.join(ROOT, 'lessons', SUBJ, k['folder'])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'lesson.html'), 'w', encoding='utf-8').write(s)
    add_ui.patch(k['folder'], PTR_M2[k['folder']], SUBJ)

for k in L:
    build(k)
print(len(L), 'math2 lessons built')
