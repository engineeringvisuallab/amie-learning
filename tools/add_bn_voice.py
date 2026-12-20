"""Add the optional Bangla teacher voice to one lesson.
Usage: python3 tools/add_bn_voice.py lessons/<subject>/<lesson> narration.json
narration.json = list of Bangla strings, one per step, SAME number/order as N in lesson.html (HANDOFF section 16).
OWNER RULE (2026-12-20): the Bangla text is PURE Bangla script. No Latin letters, no digits: technical words, letters and numbers are written in Bangla script (কিউ ওয়ান, তিনশো পাঁচ)."""
import sys,json,re
d,jf=sys.argv[1],sys.argv[2]
B=json.load(open(jf,encoding='utf8'))
p=d.rstrip('/')+'/lesson.html'
s=open(p,encoding='utf8',newline='').read()
i=s.index('const N=['); j=s.index('];',i); N=json.loads(s[i+8:j+1])
assert len(N)==len(B),(len(N),len(B))
for b in B: assert not re.search(r'[A-Za-z0-9]',b),'Latin letter or digit in Bangla text: '+b[:60]
open(d.rstrip('/')+'/narration_bn.js','w',encoding='utf8').write("/* Bangla (pure Bangla script) teacher narration for this lesson. One string per step, same order as N in lesson.html. */\nwindow.AMIEBN="+json.dumps(B,ensure_ascii=False,indent=0)+";\n")
tag='<script src="narration_bn.js"></script><script src="../../../assets/lang-voice.js"></script>'
if 'lang-voice.js' not in s:
    s=s.replace('<!--ui-end-->','<!--ui-end-->'+tag,1); open(p,'w',encoding='utf8',newline='').write(s)
print('ok',d,len(B))
