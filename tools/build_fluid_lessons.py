#!/usr/bin/env python3
"""Builds the Basic Fluid Mechanics lessons (one folder each under lessons/bfm/) from tools/lesson_template.html.
Run from the repository root:  python3 tools/build_fluid_lessons.py
Same idea as tools/build_2026_lessons.py: each lesson = data (SOL exam-script lines, N narration, T step titles) + draw() code.
Pointer targets (teacher's pointer) live in tools/add_ui.py (PTRS). After building, run python3 tools/build_catalog.py."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import add_ui

TPL = open(os.path.join(ROOT, 'tools', 'lesson_template.html')).read()
SUBJ, SUBJ_NAME = 'bfm', 'Basic Fluid Mechanics'
HEAD = "const ink=css('--ink'),mute=css('--mute'),wire=css('--wire'),good=css('--good'),red=css('--red'),line=css('--line');c.clearRect(0,0,520,520);\n"
L = []

def lesson(**k):
    L.append(k)

# ---------------------------------------------------------------- Q2(b)  (2026 paper, Section A, 8 marks)
lesson(folder='manometer-oil-mercury', tag='AMIE 2026 Q2(b)', marks=8, topic='Pressure & manometers',
 title='U-tube manometer with oil and mercury: voice lesson with BUET-pattern solution',
 meta='Interactive 2D lesson: oil flows through a nozzle and a mercury U-tube manometer measures its pressure (1.38 bar gauge at A, oil specific gravity 0.75). Find the height h by balancing pressures at the same level. Hear an English teacher and watch the BUET-style solution appear. Based on AMIE Basic Fluid Mechanics 2026 Q2(b).',
 h1='A pressure gauge made of liquid: oil and mercury in a U-tube',
 real='a pressure gauge made of liquid. Pressure is invisible, but a U-tube of <b>mercury</b> turns it into a height you can measure with a ruler. Mercury is 13.6 times heavier than water, so a pressure that needs about 14 m of water (138 kPa) needs only about 1.1 m of mercury: a tube small enough for a laboratory or a pump house.',
 hint="Oil flows through the pipe; the mercury stays still. Follow the teacher's pointer: left side, right side, then the graph where they meet.",
 aria='Pipe and nozzle carrying oil, with a U-tube of mercury below it and a graph of the two pressures',
 card='U-tube manometer: oil above, mercury below',
 data=r'''const SC=95,YA=62,XL=190,XR=250,HH=1.1414,yD=YA+.8*SC,yB=YA+(.8+HH)*SC;
const gxp=h=>60+h/1.8*430,gyp=p=>480-p/260*140;
const SOL=[
["<div class='ttl'>Ans. to the Q. No. 2(b)</div>","<u>Given:</u> specific gravity of oil, s<sub>o</sub> = 0.75; pressure at A, p<sub>A</sub> = 1.38 bar (gauge) = 138 kPa; the level D is 0.8 m below A.","<u>Assumed (missing data):</u> specific gravity of mercury s<sub>m</sub> = 13.6; &gamma;<sub>w</sub> = 9.81 kN/m&sup3;; the right limb is open to the atmosphere.","<u>To find:</u> h, the difference of mercury levels (D above B)."],
["<u>Solution:</u> Specific weights,",eq("&gamma;<sub>o</sub> = 0.75 &times; 9.81 = 7.358 kN/m&sup3;",1),eq("&gamma;<sub>m</sub> = 13.6 &times; 9.81 = 133.42 kN/m&sup3;",2)],
["Points B and C are at the same level in the same liquid (mercury) at rest. Therefore",eq("p<sub>B</sub> = p<sub>C</sub>",3)],
["<u>Left limb</u> (down from A to B through oil, depth 0.8 + h):",eq("p<sub>B</sub> = p<sub>A</sub> + &gamma;<sub>o</sub>(0.8 + h) = 138 + 7.358(0.8 + h)",4),eq("= 143.886 + 7.358 h")],
["<u>Right limb</u> (D is open to the atmosphere, p<sub>D</sub> = 0 gauge; down from D to C through mercury, depth h):",eq("p<sub>C</sub> = 0 + &gamma;<sub>m</sub> h = 133.42 h",5)],
["From (3), (4) and (5),",eq("143.886 + 7.358 h = 133.42 h"),eq("143.886 = (133.42 &minus; 7.358) h = 126.06 h"),eq("h = "+f("143.886","126.06")+" = 1.141 m",6),"<div class='box'><b>Ans.</b> &nbsp; h &asymp; 1.14 m</div>"],
["<u>Check:</u> with h = 1.1414 m, p<sub>B</sub> = 143.886 + 7.358 &times; 1.1414 = 152.28 kPa and p<sub>C</sub> = 133.42 &times; 1.1414 = 152.29 kPa, equal &nbsp; &#10003;",TH+" the mercury surface in the open limb stands about 1.14 m above the oil-mercury surface."]];
const N=[
"Welcome. Oil is flowing through a pipe and a nozzle, and we want to know its pressure at point A. Pressure is invisible, so we use a trick: a glass U-tube holding mercury, the heaviest common liquid. The oil pushes the mercury down on one side and up on the other, and the difference in levels, called h, tells us the pressure. Here the gauge pressure at A is one point three eight bar, and we must find h. Watch the oil move while the mercury sits still.",
"Step one. A manometer is all about weight, so first we find the specific weight of each liquid. Oil has specific gravity zero point seven five, so multiply by nine point eight one: seven point three five eight kilonewtons per cubic metre. Mercury is thirteen point six times heavier than water: one hundred thirty-three point four two. The question does not give the mercury value, and it allows reasonable assumptions, so we state this in the answer.",
"Step two. Look at the bottom of the U. Points B and C are at the same level, both inside the same mercury, joined without a break, and everything is at rest. In a liquid at rest, pressure is the same at the same level. So the pressure at B equals the pressure at C. This one sentence connects the left side to the right side.",
"Step three. Walk down the left side from A to B. We start from the known pressure at A: one hundred thirty-eight kilopascals, because one bar is one hundred kilopascals. Going down through oil, pressure increases by specific weight times depth. The depth is zero point eight metres down to level D, plus h more. So p B equals one thirty-eight plus seven point three five eight times, zero point eight plus h. That simplifies to one forty-three point eight eight six plus seven point three five eight h.",
"Step four. Now walk down the right side. The top of the right limb is open to the atmosphere, so the gauge pressure at D is zero. Going down through mercury, a depth of h, the pressure rises by one thirty-three point four two times h. So p C equals one thirty-three point four two h.",
"Step five. Since p B equals p C, put the two expressions equal. One forty-three point eight eight six plus seven point three five eight h equals one thirty-three point four two h. Collect the h terms: one forty-three point eight eight six equals one twenty-six point zero six times h. Divide, and h is one point one four one metres. On the graph, the left line and the right line cross exactly at this h.",
"Step six. Check. Put h equal to one point one four one four back in. The left side gives one fifty-two point two eight, the right side one fifty-two point two nine kilopascals. They agree. So the mercury in the open limb stands about one point one four metres above the oil and mercury surface. This pressure would need over fourteen metres of water, which is why mercury is used."];
const T=["Welcome: a gauge made of liquid","Part 1: the weight of each liquid","Part 2: B and C have equal pressure","Part 3: down the left limb","Part 4: down the right limb","Part 5: put them equal","Part 6: check and conclude"];''',
 draw=r'''const cd=css('--card'),t=performance.now()/1000;
const Tx=(s,x,y,col,sz,b)=>{c.fillStyle=col;c.font=(b?'bold ':'')+(sz||12)+'px system-ui,sans-serif';c.fillText(s,x,y)};
const Ln=(x0,y0,x1,y1,col,w,dash)=>{c.strokeStyle=col;c.lineWidth=w||1.5;c.setLineDash(dash?[5,4]:[]);c.beginPath();c.moveTo(x0,y0);c.lineTo(x1,y1);c.stroke();c.setLineDash([])};
const Dm=(x,y0,y1,col)=>{Ln(x,y0,x,y1,col,2);Ln(x-5,y0,x+5,y0,col,2);Ln(x-5,y1,x+5,y1,col,2)};
const Dt=(x,y,col)=>{c.fillStyle=col;c.beginPath();c.arc(x,y,5,0,7);c.fill()};
const xs=24,xm=270,xe=340,hw=18,hn=9,yArc=yB+16,xc=(XL+XR)/2,rr=(XR-XL)/2,pul=.5+.5*Math.sin(t*4);
c.beginPath();c.moveTo(xs,YA-hw);c.lineTo(xm,YA-hw);c.lineTo(xe,YA-hn);c.lineTo(xe,YA+hn);c.lineTo(xm,YA+hw);c.lineTo(xs,YA+hw);c.closePath();
c.globalAlpha=.3;c.fillStyle=wire;c.fill();c.globalAlpha=1;c.strokeStyle=ink;c.lineWidth=3;c.stroke();
for(let i=0;i<10;i++){const u=(t*.18+i/10)%1,x=u<.8?xs+(xm-xs)*u/.8:xm+(xe-xm)*(u-.8)/.2,hf=x<xm?hw:hw-(hw-hn)*(x-xm)/(xe-xm),y=YA+(((i*7)%5)-2)*hf/3.5;c.fillStyle=wire;c.beginPath();c.arc(x,y,2.6,0,7);c.fill()}
Tx('oil, s = 0.75  \u2192',xs+4,38,wire,12,true);Tx('nozzle',xe-34,YA+hn+16,mute,11);
const up=(y0,y1)=>{c.beginPath();c.moveTo(XL,y0);c.lineTo(XL,yArc);c.arc(xc,yArc,rr,Math.PI,0,true);c.lineTo(XR,y1)};
up(YA+hw,yD-30);c.strokeStyle=ink;c.lineWidth=17;c.stroke();c.strokeStyle=cd;c.lineWidth=13;c.stroke();
c.globalAlpha=.55;c.strokeStyle=wire;c.lineWidth=13;c.beginPath();c.moveTo(XL,YA);c.lineTo(XL,yB);c.stroke();c.globalAlpha=1;
c.strokeStyle=mute;c.lineWidth=13;c.beginPath();c.moveTo(XL,yB);c.lineTo(XL,yArc);c.arc(xc,yArc,rr,Math.PI,0,true);c.lineTo(XR,yD);c.stroke();
c.globalAlpha=.25+.2*pul;
if(st===2)Ln(XL-14,yB,XR+14,yB,red,5);
if(st===3){c.strokeStyle=wire;c.lineWidth=24;c.beginPath();c.moveTo(XL,YA);c.lineTo(XL,yB);c.stroke()}
if(st===4){c.strokeStyle=good;c.lineWidth=24;c.beginPath();c.moveTo(XR,yD);c.lineTo(XR,yB);c.stroke()}
c.globalAlpha=1;
Tx('mercury (s = 13.6)',xc-52,yArc+rr+18,mute,12,true);Tx('open to air',XR-26,99,mute,11);
Ln(100,yD,XR+34,yD,mute,1.2,true);Tx('D',XR+13,yD-5,mute,12,true);
Dm(150,YA,yD,mute);Tx('0.8 m',108,(YA+yD)/2+4,mute,12,true);
Dt(XL,YA,ink);Tx('A   p_A = 1.38 bar (gauge)',XL-12,38,ink,12,true);
if(st>=2){Ln(100,yB,XR+34,yB,red,1.2,true);Dt(XL,yB,red);Dt(XR,yB,red);Tx('B',XL-24,yB-5,red,12,true);Tx('C',XR+13,yB-5,red,12,true)}
if(st>=3){Dm(100,YA,yB,wire);Tx('0.8 + h',54,(YA+yB)/2+4,wire,12,true)}
if(st>=4)Dt(XR,yD,good);
const hc=st>=5?good:red;Dm(292,yD,yB,hc);Tx(st>=5?'h = 1.14 m':'h = ?',298,(yD+yB)/2+4,hc,13,true);
const LG=[[1,'\u03b3(oil) = 7.358 kN/m\u00b3',wire],[1,'\u03b3(Hg) = 133.42 kN/m\u00b3',ink],[2,'p_B = p_C (same level)',red],[3,'p_B = 143.886 + 7.358 h',wire],[4,'p_D = 0 (open to air)',mute],[4,'p_C = 133.42 h',good],[5,'h = 143.886 / 126.06',ink],[5,'h = 1.141 m',red]];
let k=0;LG.forEach(e=>{if(st>=e[0]){Tx(e[1],376,134+k*19,e[2],12,true);k++}});
if(st>=3){const Y0=480;Ln(60,342,60,Y0,mute,1.5);Ln(60,Y0,490,Y0,mute,1.5);
 [0,.5,1,1.5].forEach(h=>{Ln(gxp(h),Y0,gxp(h),Y0+4,mute,1);Tx(String(h),gxp(h)-6,Y0+16,mute,11)});
 [0,100,200].forEach(p=>{Ln(56,gyp(p),60,gyp(p),mute,1);Tx(String(p),30,gyp(p)+4,mute,11)});
 Tx('h (m)',455,Y0+30,mute,12);Tx('pressure, kPa',6,334,mute,12);
 Ln(gxp(0),gyp(143.886),gxp(1.8),gyp(143.886+7.358*1.8),wire,3);Tx('left: p_B = 143.886 + 7.358 h',66,gyp(143.9)-8,wire,12,true);
 if(st>=4){Ln(gxp(0),gyp(0),gxp(1.8),gyp(133.42*1.8),good,3);Tx('right: p_C = 133.42 h',gxp(1)+14,440,good,12,true)}
 if(st>=5){const ix=gxp(HH),iy=gyp(152.29),hp=.35+1.2*(.5+.5*Math.sin(t*.9)),lv=143.886+7.358*hp,rv=133.42*hp;
  Ln(ix,iy,ix,Y0,red,1.5,true);Dt(ix,iy,red);Tx('h = 1.141 m',ix-30,Y0+16,red,12,true);Tx('152.3 kPa',ix+10,iy+24,red,12,true);
  Ln(gxp(hp),342,gxp(hp),Y0,mute,1,true);Dt(gxp(hp),gyp(lv),wire);Dt(gxp(hp),gyp(rv),good);
  Tx('try h = '+hp.toFixed(2)+':  left '+lv.toFixed(1)+'   right '+rv.toFixed(1),66,356,ink,12);
  if(st>=6)Tx('\u2713 equal',ix+10,iy+42,good,12,true)}}
''')

# ================================================================ assemble
def build(k):
    s = TPL
    s = s.replace('../../../subjects/math1/index.html', '../../../subjects/%s/index.html' % SUBJ).replace('&larr; Mathematics-I lessons', '&larr; %s lessons' % SUBJ_NAME)
    s = s.replace('{{TITLE}}', k['title']).replace('{{META}}', k['meta'].replace('"', "'"))
    s = s.replace('{{TAGMARKS}}', '%s &middot; %d marks' % (k['tag'], k['marks']))
    s = s.replace('{{TOPLINE}}', '%s &middot; %s &middot; %s' % (SUBJ_NAME, k['topic'].replace('&', '&amp;'), k['tag']))
    s = s.replace('{{H1}}', k['h1']).replace('{{REAL}}', k['real']).replace('{{HINT}}', k['hint']).replace('{{ARIA}}', k['aria'])
    s = s.replace('{{DATA}}', k['data']).replace('{{DRAW}}', 'function draw(){' + HEAD + k['draw'] + '}\n')
    assert '{{' not in s, k['folder']
    d = os.path.join(ROOT, 'lessons', SUBJ, k['folder'])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'lesson.html'), 'w').write(s)
    add_ui.patch(k['folder'], add_ui.PTRS[k['folder']], SUBJ)

for k in L:
    build(k)
print(len(L), 'fluid lessons built')
