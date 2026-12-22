#!/usr/bin/env python3
"""List symbols in formulas that have no meaning yet.  python3 tools/sym_coverage.py [id ...]"""
import sys, os, glob, importlib.util, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import symbols as S
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ids = sys.argv[1:] or [os.path.basename(f)[:-3] for f in sorted(glob.glob(os.path.join(root, 'tools', 'sheets_data', '*.py')))]
tot_rows = tot_clean = 0
for sid in ids:
    spec = importlib.util.spec_from_file_location('m' + sid.replace('-', '_'), os.path.join(root, 'tools', 'sheets_data', sid + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    base, groups = S.load(sid)
    miss = collections.Counter(); rows = clean = shown = 0
    for g in m.DATA['formulas']:
        for r in g[1]:
            f, ms = S.scan(r[1], g[0], base, groups); rows += 1
            if not ms: clean += 1
            if f: shown += 1
            for t in ms: miss[t] += 1
    tot_rows += rows; tot_clean += clean
    print('%-14s rows %3d  fully covered %3d  with a legend %3d | missing: %s' % (sid, rows, clean, shown, ' '.join('%s(%d)' % kv for kv in miss.most_common(70))))
print('TOTAL rows', tot_rows, 'fully covered', tot_clean)
