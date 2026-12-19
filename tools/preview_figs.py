import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from exam_figures import FIG
from playwright.sync_api import sync_playwright
keys = [k for k in FIG if (len(sys.argv) < 2 or k[1] in sys.argv[1:])]
h = '<html><body style="margin:0;background:#fff;font:12px sans-serif"><div style="display:flex;flex-wrap:wrap;gap:10px;padding:10px">'
for k in keys:
    for s, c in FIG[k]:
        h += f'<div style="border:1px solid #ccc;width:470px;padding:4px"><b>{k[1]}</b><br>{s}<div style="font-style:italic">{c}</div></div>'
h += '</div></body></html>'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1000, 'height': 800}); pg.set_content(h)
    pg.screenshot(path='/home/claude/preview_figs.png', full_page=True); b.close()
print(len(keys))
