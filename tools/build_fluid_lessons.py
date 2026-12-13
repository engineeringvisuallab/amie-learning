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

# ---------------------------------------------------------------- Q6(b)  (2026 paper, Section A, 7 marks)
lesson(folder='triangular-notch', tag='AMIE 2026 Q6(b)', marks=7, topic='Flow measurement',
 title='Triangular (V) notch discharge formula: voice lesson with BUET-pattern solution',
 meta='Interactive 2D lesson: name six discharge measuring devices and deduce the flow rate through a triangular notch, Q = (8/15) Cd sqrt(2g) tan(theta/2) H^(5/2), by adding thin strips. Hear an English teacher and watch the BUET-style solution appear. Based on AMIE Basic Fluid Mechanics 2026 Q6(b).',
 h1='One height tells the flow: water through a V-shaped notch',
 real='a V-shaped cut in a plate across an irrigation channel or stream. No costly meter is needed: measure only the height <b>H</b> of the water above the bottom point of the V, and the formula gives the flow in litres per second. Slice the flowing water into thin strips, find the flow of one strip, then add all the strips.',
 hint="A thin strip sweeps from the surface down to the apex. Arrows on the right show the speed, which grows with depth. The graph adds the strips up.",
 aria='Front view of a plate with a V-shaped notch, a thin water strip, speed arrows and a graph of strip flow against depth',
 card='Triangular notch: add up thin strips of flow',
 data=r'''const XC=260,YS=105,YAP=255,HP=150,hs=()=>(performance.now()/1000*.2)%1;
const ifx=h=>60+h*410,ify=v=>480-v/.4*125,ig=h=>(1-h)*Math.sqrt(h);
const SOL=[
["<div class='ttl'>Ans. to the Q. No. 6(b)</div>","<u>Given:</u> a triangular (V) notch of included angle &theta;, with water head H above the apex.","<u>To find:</u> (i) names of six discharge measuring devices; (ii) an expression for the flow rate Q through the notch."],
["<u>(i) Discharge measuring devices:</u>","1. Venturimeter &nbsp;&nbsp; 2. Orifice meter &nbsp;&nbsp; 3. Flow nozzle","4. Pitot tube &nbsp;&nbsp; 5. Rotameter &nbsp;&nbsp; 6. Notch and weir"],
["<u>(ii) Triangular notch:</u> Let C<sub>d</sub> = coefficient of discharge. Consider a thin horizontal strip of thickness dh at a depth h below the free surface. Its width is",eq("b = 2(H &minus; h) tan(&theta;/2)",1)],
["Velocity through the strip (Torricelli),",eq("v = &radic;(2gh)",2),"Theoretical discharge through the strip, dQ = v &times; b dh,",eq("dQ = &radic;(2gh) &middot; 2(H &minus; h) tan(&theta;/2) dh",3)],
["Integrating (3) from h = 0 to h = H,",eq("Q<sub>th</sub> = 2&radic;(2g) tan(&theta;/2) &int;<sub>0</sub><sup>H</sup> (H &minus; h) h<sup>1/2</sup> dh",4),eq("= 2&radic;(2g) tan(&theta;/2) [ "+f("2","3")+" H h<sup>3/2</sup> &minus; "+f("2","5")+" h<sup>5/2</sup> ]<sub>0</sub><sup>H</sup>"),eq("= 2&radic;(2g) tan(&theta;/2) &middot; "+f("4","15")+" H<sup>5/2</sup>"),eq("Q<sub>th</sub> = "+f("8","15")+" &radic;(2g) tan(&theta;/2) H<sup>5/2</sup>",5)],
["Actual discharge Q = C<sub>d</sub> Q<sub>th</sub> (jet contraction and friction),",eq("Q = "+f("8","15")+" C<sub>d</sub> &radic;(2g) tan(&theta;/2) H<sup>5/2</sup>",6),"<div class='box'><b>Ans.</b> &nbsp; Q = (8/15) C<sub>d</sub> &radic;(2g) tan(&theta;/2) H<sup>5/2</sup></div>","<u>Special case:</u> for a right-angled notch (&theta; = 90&deg;), tan 45&deg; = 1, so Q = 2.362 C<sub>d</sub> H<sup>5/2</sup> (g = 9.81 m/s&sup2;)."]];
const N=[
"Welcome. An engineer wants to know how much water flows in a channel. One simple way is to put a plate across the flow with a V-shaped cut, called a triangular notch, and measure only one thing: the height of the water above the bottom point of the V. We call it H. We will deduce the rule that turns that height into the flow rate. The question has two parts: name six discharge measuring devices, then deduce the notch formula.",
"Step one. Six devices that measure discharge: the venturimeter, the orifice meter, the flow nozzle, the pitot tube, the rotameter, and the notch or weir. The first three squeeze the flow in a pipe and read a pressure difference. The pitot tube reads the speed at a point. The rotameter lifts a float in a tapered tube. The notch and the weir are for open channels, and the notch is our device.",
"Step two. Slice the water in the notch into thin horizontal strips, like slicing a loaf. Take one strip at depth h below the free surface, with a very small thickness d h. How wide is it? The notch is a V, so it is widest at the top and zero at the apex. At depth h the strip is H minus h above the apex, and each side spreads out by tan of half the angle. So the width b equals two times H minus h, times tan theta over two.",
"Step three. How fast does water leave through this strip? Water at depth h behaves like water that fell through the height h, so its speed is the square root of two g h. Look at the arrows on the right: deeper water is faster. The flow through the strip is speed times area, and the area is b times d h. So d Q equals root two g h, times two, H minus h, tan theta over two, d h.",
"Step four. Every strip adds a little flow, so we add them all, from the surface where h is zero, down to the apex where h equals H. That addition is an integral. The graph shows what each strip contributes, and the shaded area is the total. Take out the constants and integrate H minus h, times h to the half. We get two thirds H h to the three halves, minus two fifths h to the five halves. At h equal to H, two thirds minus two fifths is four fifteenths, so we get four fifteenths H to the five halves. The theoretical discharge is eight fifteenths, root two g, tan theta over two, H to the five halves.",
"Step five. Real water does not behave exactly like this, because the jet contracts and there is friction. So we multiply by the coefficient of discharge, C d. The answer: Q equals eight fifteenths C d, root two g, tan theta over two, H to the five halves. For a right-angled notch, tan forty-five degrees is one, and the formula becomes two point three six two C d H to the five halves. For example, with H equal to zero point two metres and C d zero point six, the flow is about twenty-five litres per second. Doubling H makes the flow about five point seven times larger."];
const T=["Welcome: water over a V","Part 1: six discharge devices","Part 2: a thin strip and its width","Part 3: speed and flow of one strip","Part 4: add all the strips","Part 5: the answer"];''',
 draw=r'''const t=performance.now()/1000,cd=css('--card'),hf=st<4?.4:hs(),yh=YS+hf*HP,hw=(1-hf)*HP;
const Tx=(s,x,y,col,sz,b)=>{c.fillStyle=col;c.font=(b?'bold ':'')+(sz||12)+'px system-ui,sans-serif';c.fillText(s,x,y)};
const Ln=(x0,y0,x1,y1,col,w,dash)=>{c.strokeStyle=col;c.lineWidth=w||1.5;c.setLineDash(dash?[5,4]:[]);c.beginPath();c.moveTo(x0,y0);c.lineTo(x1,y1);c.stroke();c.setLineDash([])};
const Dm=(x,y0,y1,col)=>{Ln(x,y0,x,y1,col,2);Ln(x-5,y0,x+5,y0,col,2);Ln(x-5,y1,x+5,y1,col,2)};
const Dt=(x,y,col)=>{c.fillStyle=col;c.beginPath();c.arc(x,y,5,0,7);c.fill()};
c.globalAlpha=.16;c.fillStyle=ink;c.fillRect(20,60,480,220);c.globalAlpha=1;c.strokeStyle=ink;c.lineWidth=2;c.strokeRect(20,60,480,220);
c.beginPath();c.moveTo(XC-195,60);c.lineTo(XC+195,60);c.lineTo(XC,YAP);c.closePath();c.fillStyle=cd;c.fill();
c.beginPath();c.moveTo(XC-HP,YS);c.lineTo(XC+HP,YS);c.lineTo(XC,YAP);c.closePath();c.fillStyle='rgba(70,140,210,.5)';c.fill();
c.beginPath();c.moveTo(XC-195,60);c.lineTo(XC,YAP);c.lineTo(XC+195,60);c.strokeStyle=ink;c.lineWidth=3;c.stroke();
Ln(XC-HP,YS,XC+HP,YS,'rgb(70,140,210)',2.5);
Dm(70,YS,YAP,ink);Tx('H',52,(YS+YAP)/2+4,ink,14,true);Ln(70,YS,XC-HP,YS,mute,1,true);Ln(70,YAP,XC,YAP,mute,1,true);
c.beginPath();c.arc(XC,YAP,40,-Math.PI*.75,-Math.PI*.25);c.strokeStyle=wire;c.lineWidth=2;c.stroke();Tx('\u03b8',XC-4,YAP-46,wire,14,true);
if(st>=2){c.globalAlpha=.65;c.fillStyle=red;c.fillRect(XC-hw,yh-4,2*hw,8);c.globalAlpha=1;c.strokeStyle=red;c.lineWidth=1.5;c.strokeRect(XC-hw,yh-4,2*hw,8);
 if(st<4){Dm(XC-hw-16,YS,yh,red);Tx('h',XC-hw-32,(YS+yh)/2+4,red,13,true);Tx('b = 2(H \u2212 h) tan(\u03b8/2)',XC-72,yh-10,red,12,true);Tx('dh',XC+hw+6,yh+4,red,12,true)}}
if(st>=3){Ln(420,YS,420,YAP,mute,1.5);for(let k=1;k<=6;k++){const y=YS+k/6*HP,l=70*Math.sqrt(k/6);Ln(420,y,420+l,y,wire,2);Ln(420+l,y,420+l-6,y-3,wire,2);Ln(420+l,y,420+l-6,y+3,wire,2)}
 const lv=70*Math.sqrt(hf);Ln(420,yh,420+lv,yh,red,3.5);Dt(420+lv,yh,red);Tx('v = \u221a(2gh)',424,YS-8,wire,12,true)}
Tx(['','','a thin strip at depth h, thickness dh','dQ = (speed) \u00d7 (width) \u00d7 dh','add up all the strips: integrate from h = 0 to H','actual Q = Cd \u00d7 theoretical Q'][st],24,322,ink,13,true);
if(st>=4){const Y0=480,hm=st>=5?1:hf;Ln(60,350,60,Y0,mute,1.5);Ln(60,Y0,480,Y0,mute,1.5);
 Tx('0',54,Y0+16,mute,11);Tx('H',ifx(1)-4,Y0+16,mute,12,true);Tx('depth h  \u2192',400,Y0+30,mute,12);Tx('dQ per dh  \u221d (H \u2212 h)\u221ah',66,352,ink,12,true);
 c.beginPath();c.moveTo(ifx(0),Y0);for(let i=0;i<=80;i++){const h=hm*i/80;c.lineTo(ifx(h),ify(ig(h)))}c.lineTo(ifx(hm),Y0);c.closePath();c.globalAlpha=.35;c.fillStyle=good;c.fill();c.globalAlpha=1;
 c.beginPath();for(let i=0;i<=120;i++){const h=i/120;i?c.lineTo(ifx(h),ify(ig(h))):c.moveTo(ifx(h),ify(ig(h)))}c.strokeStyle=ink;c.lineWidth=2.5;c.stroke();
 if(st===4){Ln(ifx(hm),Y0,ifx(hm),ify(ig(hm)),red,2);Dt(ifx(hm),ify(ig(hm)),red)}
 if(st>=5){Tx('area = (4/15) H^(5/2)',ifx(.45),440,ink,13,true);Tx('90\u00b0 notch, H = 0.2 m, Cd = 0.6:',290,352,mute,12);Tx('Q = 0.0254 m\u00b3/s (25.4 L/s)',290,368,good,12,true)}}
if(st===1){c.fillStyle=cd;c.globalAlpha=.96;c.fillRect(30,50,460,250);c.globalAlpha=1;c.strokeStyle=ink;c.lineWidth=2;c.strokeRect(30,50,460,250);
 Tx('Six ways to measure discharge',50,80,ink,14,true);const nm=['1   Venturimeter','2   Orifice meter','3   Flow nozzle','4   Pitot tube','5   Rotameter','6   Notch and weir (V and rectangular)'],ac=Math.floor(t*1.2)%6;
 nm.forEach((s,i)=>Tx(s,60,112+i*30,i===ac?wire:ink,i===ac?16:15,i===ac))}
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
