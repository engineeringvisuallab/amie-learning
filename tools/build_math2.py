#!/usr/bin/env python3
"""Mathematics-II: writes assets/questions_math2.js and patches ONLY the math2 entries in assets/catalog.js.
Run from the repo root:  python3 tools/build_math2.py   (safe to re-run; other subjects are untouched)
If tools/build_catalog.py is ever run (it rewrites the whole catalog), run this script again afterwards."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from math2_data import PAPERS, TOPICS, LESSONS, Q, CONFIRM
from math2_solutions import SOL
# every part listed in the papers must have a printed question, and nothing extra
for p in PAPERS:
    want = {'Q%s(%s)' % (n, s) for n, ss in p['parts'].items() for s in ss}
    assert want == set(Q[p['id']]), (p['id'], want ^ set(Q[p['id']]))
for f, _, tp, qs in LESSONS:
    assert os.path.exists(os.path.join(ROOT, 'lessons', 'math2', f, 'lesson.html')), f
    assert tp in TOPICS, tp
    for pid, k, m in qs: assert Q[pid][k][0] == m, (f, pid, k)
# readings the owner must confirm are marked on the question card itself
FLAG = {(p, k): m for p, k, m in CONFIRM}
for key in SOL: assert key[0] in Q and key[1] in Q[key[0]], key
miss = [(p, k) for p in Q for k in Q[p] if (p, k) not in SOL]
out = {}
for p, d in Q.items():
    out[p] = {}
    for k, (m, t) in d.items():
        if (p, k) in FLAG: t += '<div class="exwarn"><b>&#9888; Reading to confirm:</b> ' + FLAG[(p, k)] + '</div>'
        out[p][k] = [m, t] + ([SOL[(p, k)]] if (p, k) in SOL else [])
open(os.path.join(ROOT, 'assets', 'questions_math2.js'), 'w', encoding='utf-8', newline='').write(
    'window.AMIEQ=window.AMIEQ||{};window.AMIEQ.math2=' + json.dumps(out, ensure_ascii=False) + ';\n')
path = os.path.join(ROOT, 'assets', 'catalog.js')
s = open(path, encoding='utf-8', newline='').read()
a, b = s.index('{'), s.rindex('}') + 1
head, tail, d = s[:a], s[b:], json.loads(s[a:b])
d['subjects']['math2'].update(status='live', href='subjects/math2/index.html',
    blurb='Integration, areas and volumes, numerical methods and differential equations, solved step by step in exam style.')
d['math2'] = dict(papers=PAPERS, topics=TOPICS, lessons=[dict(folder=f, title=t, topic=tp, qs=[list(x) for x in qs]) for f, t, tp, qs in LESSONS])
open(path, 'w', encoding='utf-8', newline='').write(head + json.dumps(d, ensure_ascii=False) + tail)
print('missing solutions:', miss)
print('math2:', sum(len(v) for v in Q.values()), 'printed question parts in', len(PAPERS), 'papers;', len(LESSONS), 'lessons')
