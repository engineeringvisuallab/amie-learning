#!/usr/bin/env python3
"""Adds (or refreshes) ONLY the Chemistry entry in assets/catalog.js. Safe to re-run; every other subject is left exactly as it is.
Run from the repository root after tools/build_chem_lessons.py:   python3 tools/add_chem_catalog.py
If tools/build_catalog.py is ever run (it rewrites the whole file), run this script again afterwards."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from chem_data import PAPERS, TOPICS, LESSONS
path = os.path.join(ROOT, 'assets', 'catalog.js')
s = open(path, encoding='utf-8', newline='').read()
a, b = s.index('{'), s.rindex('}') + 1
head, tail, d = s[:a], s[b:], json.loads(s[a:b])
for f, _, tp, _ in LESSONS:
    assert os.path.exists(os.path.join(ROOT, 'lessons', 'chem', f, 'lesson.html')), f
    assert tp in TOPICS, tp
sub = d['subjects']['chem']
sub.update(status='live', href='subjects/chem/index.html', blurb='Equilibrium, kinetics, solutions and more, taught with moving molecules and a voice teacher.')
d['chem'] = dict(papers=PAPERS, topics=TOPICS, lessons=[dict(folder=f, title=t, topic=tp, qs=[list(q) for q in qs]) for f, t, tp, qs in LESSONS])
open(path, 'w', encoding='utf-8', newline='').write(head + json.dumps(d, ensure_ascii=False) + tail)
print('chemistry catalog updated:', len(LESSONS), 'lessons')
