#!/usr/bin/env python3
"""Engineering Materials (engmat): writes assets/questions_engmat.js and patches ONLY the engmat entries in assets/catalog.js.
Run from the repo root:  python3 tools/build_materials.py   (safe to re-run; other subjects are untouched)
If tools/build_catalog.py is ever run (it rewrites the whole catalog), run this script again afterwards."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from materials_data import PAPERS, TOPICS, LESSONS, Q
for p in PAPERS:
    want = set()
    for n, ss in p['parts'].items():
        for s in ss: want.add('Q%s' % n if s == '-' else 'Q%s(%s)' % (n, s))
    assert want == set(Q[p['id']]), (p['id'], want ^ set(Q[p['id']]))
    tot = sum(Q[p['id']][k][0] for k in Q[p['id']])
    assert tot == 140, (p['id'], tot)   # 7 questions x 20 marks, answer any 5 = 100
for f, _, tp, qs in LESSONS:
    assert os.path.exists(os.path.join(ROOT, 'lessons', 'engmat', f, 'lesson.html')), f
    assert tp in TOPICS, tp
    for pid, k, m in qs: assert Q[pid][k][0] == m, (f, pid, k)
out = {p: {k: [m, t] for k, (m, t) in d.items()} for p, d in Q.items()}
open(os.path.join(ROOT, 'assets', 'questions_engmat.js'), 'w', encoding='utf-8', newline='').write(
    'window.AMIEQ=window.AMIEQ||{};window.AMIEQ.engmat=' + json.dumps(out, ensure_ascii=False) + ';\n')
path = os.path.join(ROOT, 'assets', 'catalog.js')
s = open(path, encoding='utf-8', newline='').read()
a, b = s.index('{'), s.rindex('}') + 1
head, tail, d = s[:a], s[b:], json.loads(s[a:b])
d['subjects']['engmat'].update(status='live', href='subjects/engmat/index.html',
    blurb='Cement, concrete, aggregates, timber, bricks, plastics and corrosion: past AMIE questions, solved step by step in exam style.')
d['engmat'] = dict(papers=PAPERS, topics=TOPICS, lessons=[dict(folder=f, title=t, topic=tp, qs=[list(x) for x in qs]) for f, t, tp, qs in LESSONS])
open(path, 'w', encoding='utf-8', newline='').write(head + json.dumps(d, ensure_ascii=False) + tail)
print('engmat:', sum(len(v) for v in Q.values()), 'printed question parts in', len(PAPERS), 'papers;', len(LESSONS), 'lessons')
