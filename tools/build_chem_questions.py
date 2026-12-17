#!/usr/bin/env python3
"""Writes assets/questions_chem.js: printed question + quick solution for every chemistry part that has no voice lesson (shown on the subject page).
Also checks that EVERY question part has either a lesson or a quick solution. Run from the repo root after changing tools/chem_data.py or chem_solutions.py."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from chem_data import Q, LESSONS, PAPERS
from chem_solutions import SOL
covered = {(p, k) for _, _, _, qs in LESSONS for p, k, _ in qs}
out, missing = {}, []
for p, d in Q.items():
    out[p] = {}
    for k, (m, t) in d.items():
        if (p, k) in covered: continue
        if (p, k) in SOL: out[p][k] = [m, t, SOL[(p, k)]]
        else: missing.append((p, k)); out[p][k] = [m, t]
# every lesson tag must exist as a printed question
for f, _, _, qs in LESSONS:
    for p, k, m in qs:
        assert k in Q[p], (f, p, k)
        assert Q[p][k][0] == m, ('marks differ', f, p, k, Q[p][k][0], m)
open(os.path.join(ROOT, 'assets', 'questions_chem.js'), 'w', encoding='utf-8').write('window.AMIEQ=window.AMIEQ||{};window.AMIEQ.chem=' + json.dumps(out, ensure_ascii=False) + ';\n')
tot = sum(len(v) for v in Q.values())
print(tot, 'question parts:', len(covered), 'have a voice lesson,', sum(1 for p in out for k in out[p] if len(out[p][k]) == 3), 'have a quick solution,', len(missing), 'missing', missing)
