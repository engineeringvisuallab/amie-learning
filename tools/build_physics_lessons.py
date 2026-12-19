#!/usr/bin/env python3
"""Builds the Physics lessons (one folder each under lessons/physics/) from tools/lesson_template.html.
Run from the repository root:  python3 tools/build_physics_lessons.py && python3 tools/build_physics.py
Same idea as tools/build_chem_lessons.py: each lesson = data (SOL exam-script lines, N narration, T step titles) + draw() code.
The printed question (exactly as in the exam, marks at the right) is put above the solution. Pointer targets: tools/physics_pointers.py."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import add_ui
from physics_pointers import PTR_PHY
from physics_data import LESSONS as PL, Q as PQ, PAPERS as PP
SHORT = {x['id']: x['short'] for x in PP}

TPL = open(os.path.join(ROOT, 'tools', 'lesson_template.html'), newline='').read()
SUBJ, SUBJ_NAME = 'physics', 'Physics'
HEAD = "const ink=css('--ink'),mute=css('--mute'),wire=css('--wire'),good=css('--good'),red=css('--red'),line=css('--line');c.clearRect(0,0,520,520);\n"
HELP = r'''const t=performance.now()/1000,cd=css('--card');
const Tx=(s,x,y,col,sz,b)=>{c.fillStyle=col;c.font=(b?'bold ':'')+(sz||12)+'px system-ui,sans-serif';c.fillText(s,x,y)};
const Ln=(x0,y0,x1,y1,col,w,dash)=>{c.strokeStyle=col;c.lineWidth=w||1.5;c.setLineDash(dash?[5,4]:[]);c.beginPath();c.moveTo(x0,y0);c.lineTo(x1,y1);c.stroke();c.setLineDash([])};
const Dt=(x,y,col,r)=>{c.fillStyle=col;c.beginPath();c.arc(x,y,r||5,0,7);c.fill()};
const Bx=(x,y,w,h,col,a)=>{c.globalAlpha=a==null?.5:a;c.fillStyle=col;c.fillRect(x,y,w,h);c.globalAlpha=1;c.strokeStyle=col;c.lineWidth=2;c.strokeRect(x,y,w,h)};
const AR=(x0,y0,x1,y1,col,w)=>{Ln(x0,y0,x1,y1,col,w||3);const a=Math.atan2(y1-y0,x1-x0);c.fillStyle=col;c.beginPath();c.moveTo(x1,y1);c.lineTo(x1-10*Math.cos(a-.4),y1-10*Math.sin(a-.4));c.lineTo(x1-10*Math.cos(a+.4),y1-10*Math.sin(a+.4));c.closePath();c.fill()};
'''
L = []
def lesson(**k): L.append(k)

# ================================================================ LESSON 1  (Oct 2025 Q1)
lesson(folder='kinetic-theory-molecule-energy', tag='AMIE Oct 2025 Q1(a), Q1(b), Q1(c)', marks='4 + 12 + 4 marks', topic='Kinetic theory and thermodynamics',
 title='Kinetic theory of gases: assumptions, pressure and mean kinetic energy 3/2 kT (voice lesson with exam script)',
 meta='Interactive 2D lesson: molecules bounce in a box. Learn the assumptions of the kinetic theory, derive the pressure of a gas, prove that the mean translational kinetic energy of one molecule is three halves kT, and calculate it at 305 K. Hear an English teacher while the exam answer is written. Based on AMIE Physics Oct 2025 Q1(a), (b), (c).',
 h1='Kinetic theory of gases: why one molecule carries 3/2 kT of energy',
 real='<b>Why a tyre gets hard and a balloon grows on a hot day:</b> a gas is a crowd of tiny molecules hitting the walls again and again. Each hit pushes, and millions of hits per second feel like steady <b>pressure</b>. Hotter gas means faster molecules, harder hits, higher pressure. The kinetic theory turns this picture into exact formulas, and it is the base of every engine, compressor and refrigerator.',
 hint="Watch the box: molecules fly at random. From step 3 one red molecule bounces between two walls. Follow the teacher's pointer to the wall, the bars and the graph.",
 aria='A box with moving gas molecules, one highlighted molecule hitting a wall, bars of u squared, and a graph of kinetic energy against temperature',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 1(a), 1(b) and 1(c)</div>","<u>Given:</u> a perfect (ideal) gas of N molecules in a closed vessel at absolute temperature T."],
["<u>Ans. to Q. No. 1(a)</u>","<u>Fundamental assumptions of the kinetic theory of gases:</u>","1. A gas consists of a very large number of identical molecules, always in rapid random motion.","2. The volume of the molecules is negligible compared with the volume of the container.","3. There is no force of attraction or repulsion between the molecules, except during a collision.","4. All collisions (molecule with molecule, molecule with wall) are perfectly elastic: no kinetic energy is lost.","5. Between collisions a molecule moves in a straight line with uniform velocity; the time of a collision is negligible compared with the time between collisions.","6. The motion is completely random, every direction is equally likely, and the effect of gravity is neglected."],
["<u>Ans. to Q. No. 1(b)</u>","<u>To show:</u> mean kinetic energy of translation of one molecule = "+f("3","2")+" kT.","<u>Solution:</u> Let a cube of side l contain N molecules, each of mass m. Let one molecule have velocity components u, v, w along x, y, z.",eq("c&sup2; = u&sup2; + v&sup2; + w&sup2;",1),"Take the wall perpendicular to the x-axis. Before the elastic collision the x-momentum is +mu, after it is &minus;mu.",eq("change of momentum = mu &minus; (&minus;mu) = 2mu",2),"The molecule goes to the opposite wall and back, a distance 2l, at speed u. Time between two hits on the same wall:",eq("t = "+f("2l","u"),3),"Force = change of momentum per second,",eq("F<sub>1</sub> = "+f("2mu","2l/u")+" = "+f("mu&sup2;","l"),4)],
["For all N molecules, the total force on this wall is",eq("F = "+f("m","l")+"(u<sub>1</sub>&sup2; + u<sub>2</sub>&sup2; + &hellip; + u<sub>N</sub>&sup2;) = "+f("mN","l")+" <span style='text-decoration:overline'>u&sup2;</span>",5),"Pressure = force / area, and the area of the wall is l&sup2;.",eq("P = "+f("F","l&sup2;")+" = "+f("mN <span style='text-decoration:overline'>u&sup2;</span>","l&sup3;")+" = "+f("mN <span style='text-decoration:overline'>u&sup2;</span>","V"),6),"where V = l&sup3; is the volume of the gas."],
["The motion is random, so no direction is preferred:",eq("<span style='text-decoration:overline'>u&sup2;</span> = <span style='text-decoration:overline'>v&sup2;</span> = <span style='text-decoration:overline'>w&sup2;</span>",7),"From (1), <span style='text-decoration:overline'>c&sup2;</span> = 3<span style='text-decoration:overline'>u&sup2;</span>, so",eq("<span style='text-decoration:overline'>u&sup2;</span> = "+f("<span style='text-decoration:overline'>c&sup2;</span>","3"),8),"Putting (8) in (6),",eq("P = "+f("1","3")+" "+f("mN","V")+" <span style='text-decoration:overline'>c&sup2;</span>",9),"<div class='box'>PV = "+f("1","3")+" mN <span style='text-decoration:overline'>c&sup2;</span></div>"],
["For a perfect gas of N molecules, where k is Boltzmann&rsquo;s constant,",eq("PV = NkT",10),"From (9) and (10):",eq(f("1","3")+" mN <span style='text-decoration:overline'>c&sup2;</span> = NkT &nbsp;&rArr;&nbsp; m<span style='text-decoration:overline'>c&sup2;</span> = 3kT",11),eq(f("1","2")+" m<span style='text-decoration:overline'>c&sup2;</span> = "+f("3","2")+" kT",12),"<div class='box'>Mean K.E. of translation of one molecule = "+f("3","2")+" kT</div>","It depends only on T, not on the kind of gas. &nbsp; Hence shown. &nbsp;"+TH],
["<u>Ans. to Q. No. 1(c)</u>","<u>Given:</u> T = 305 K. <u>Assumed:</u> k = 1.38 &times; 10<sup>&minus;23</sup> J K<sup>&minus;1</sup> (not given in the question).","<u>To find:</u> average kinetic energy E of a molecule.","<u>Solution:</u> from (12),",eq("E = "+f("3","2")+" kT = "+f("3","2")+" &times; (1.38 &times; 10<sup>&minus;23</sup>) &times; 305",13),"<div class='box'>E = 6.31 &times; 10<sup>&minus;21</sup> J</div>","In electron-volt: "+f("6.31 &times; 10<sup>&minus;21</sup>","1.6 &times; 10<sup>&minus;19</sup>")+" &asymp; 0.039 eV &nbsp;&#10003;"]];
const N=[
"Welcome. Look at the box. It holds a gas, and inside it a huge number of tiny molecules fly around at random, bumping into each other and into the walls. The question has three parts. First, the assumptions we make about such a gas. Second, a proof that the average translational kinetic energy of one molecule is three halves k T. And third, a number: that energy at three hundred and five kelvin. Watch the box: no molecule keeps a straight path for long.",
"Part a. The assumptions of the kinetic theory. One: the gas is made of a very large number of identical molecules, moving at random. Two: the molecules are so small that their own volume is negligible compared with the box. Three: there are no forces between molecules, except at the moment of a collision. Four: collisions are perfectly elastic, so no kinetic energy is lost. Five: between collisions a molecule moves in a straight line at steady speed, and a collision lasts a very short time. Six: motion is random in every direction, and gravity is ignored. Exam tip: write these as short numbered points. Four marks means about four good points.",
"Part b begins. Take a cube of side l holding N molecules, each of mass m. Follow just one molecule, with velocity components u, v and w. Its speed squared, c squared, is u squared plus v squared plus w squared. Now watch the red molecule hit the wall that is square to the x axis. Before the hit, its momentum along x is plus m u. After an elastic bounce it is minus m u. So the change in momentum is two m u. It then flies to the far wall and back, a distance two l, at speed u. So the time between two hits on the same wall is two l over u. Force is change of momentum per second, so one molecule gives a force of m u squared over l.",
"Step three. Now add up all N molecules. Each has its own u, so the total force on the wall is m over l, times the sum of all the u squared values. Look at the bars: that sum divided by N is the mean value, written u bar squared. So the force is m N u bar squared over l. Pressure is force per area, and the wall area is l squared. So the pressure is m N u bar squared over l cubed. And l cubed is the volume V. So P equals m N u bar squared over V. Tiny hits, millions per second, feel like one steady push. That is gas pressure.",
"Step four. We have the speed along x only. But the molecules move in all directions equally, so no direction is special. Therefore u bar squared, v bar squared and w bar squared are equal. From the first equation, c bar squared is the sum of the three, so u bar squared is one third of c bar squared. Look at the long bar: it is split into three equal pieces. Put this in the pressure formula. We get P V equals one third m N c bar squared. This is the key result of the kinetic theory.",
"Step five. Now the link with temperature. For a perfect gas of N molecules, P V equals N k T, where k is the Boltzmann constant. Both expressions equal P V, so one third m N c bar squared equals N k T. N cancels. So m c bar squared equals three k T. Divide by two: half m c bar squared equals three halves k T. The left side is the mean translational kinetic energy of one molecule. So it is three halves k T. Hence shown. Look at the graph: a straight line through the origin. The energy depends only on temperature, not on the type of gas. Double the kelvin temperature and the energy doubles.",
"Part c. The numerical. Energy equals three halves k T. The question does not give k, so we state that we take the Boltzmann constant as one point three eight times ten to the minus twenty three joule per kelvin. T is three hundred and five. One point five times one point three eight times three hundred and five gives six point three one times ten to the minus twenty one joules. In electron volts, that is about zero point zero three nine. Check on the graph: the point sits on the line at three hundred and five kelvin. Exam tip: write the value of k you assume, and always give the unit."];
const T=["Welcome: a box of gas","Part (a): the assumptions","Part (b) 1: one molecule, one wall","Part (b) 2: all molecules, pressure","Part (b) 3: all directions equal","Part (b) 4: the link with temperature","Part (c): the numerical"];
const GX0=64,GX1=490,GY0=486,GY1=322,KB=0.0138,EE=T0=>1.5*KB*T0,TX=T0=>GX0+T0/400*(GX1-GX0),EY=e=>GY0-e/9*(GY0-GY1);''',
 draw=HELP + r'''const tri=v=>{v=v%2;if(v<0)v+=2;return v<1?v:2-v};
const BX=24,BY=56,BW=226,BH=190,one=(st>=2&&st<=3);
c.strokeStyle=ink;c.lineWidth=4;c.lineJoin='round';c.strokeRect(BX,BY,BW,BH);
Tx(st<=1?'gas in a closed box':'cube of side l, N molecules, mass m each',BX,BY-12,mute,12,true);
let hx=0,hdir=1;
for(let i=0;i<14;i++){const sp=.28+((i*37)%10)/30,sp2=.22+((i*53)%10)/32;
 let x=BX+10+tri(t*sp+i*.37)*(BW-20),y=BY+10+tri(t*sp2+i*.61)*(BH-20);
 const hl=(i==0&&one);if(hl){y=BY+BH/2;x=BX+10+tri(t*.45)*(BW-20);hx=x;hdir=((t*.45)%2)<1?1:-1}
 c.globalAlpha=(one&&!hl)?.3:1;Dt(x,y,hl?red:wire,hl?8:6);c.globalAlpha=1;
 if(hl){AR(x,y,x+hdir*34,y,red,2.5);Tx('u',x+hdir*14,y-10,red,14,true)}}
if(st==2){if(hx>BX+BW-20)Ln(BX+BW,BY,BX+BW,BY+BH,red,7);if(hx<BX+20)Ln(BX,BY,BX,BY+BH,red,7)}
if(st>=2){Ln(BX,BY+BH+14,BX+BW,BY+BH+14,mute,1.5);Tx('l',BX+BW/2-3,BY+BH+30,mute,13,true)}
if(st==3){Ln(BX+BW,BY,BX+BW,BY+BH,red,6);[90,150,210].forEach(y=>AR(BX+BW+2,y,BX+BW+24,y,red,3))}
// legend (right of box), only the lines of the current step
const LG=[[1,'1. many identical molecules',ink],[1,'2. molecule volume negligible',ink],[1,'3. no forces, except in a hit',ink],[1,'4. collisions perfectly elastic',ink],[1,'5. straight lines between hits',ink],[1,'6. random motion, no gravity',ink],
 [2,'momentum change = 2mu',red],[2,'round trip time = 2l / u',wire],[2,'F\u2081 = mu\u00b2 / l',good],
 [3,'F = (m / l) \u03a3u\u00b2',wire],[3,'P = F / l\u00b2',ink],[3,'P = mN\u0075\u0304\u00b2 / V',red],
 [4,'u\u0304\u00b2 = v\u0304\u00b2 = w\u0304\u00b2',ink],[4,'u\u0304\u00b2 = c\u0304\u00b2 / 3',wire],[4,'PV = (1/3) m N c\u0304\u00b2',red],
 [5,'PV = NkT',ink],[5,'(1/3) m N c\u0304\u00b2 = NkT',wire],[5,'(1/2) m c\u0304\u00b2 = (3/2) kT',red],
 [6,'E = (3/2) k T',ink],[6,'k = 1.38e-23 J/K',wire],[6,'T = 305 K',wire],[6,'E = 6.31e-21 J',red]];
let k=0;LG.forEach(e=>{if(st==e[0]){Tx(e[1],276,70+k*21,e[2],13,true);k++}});
if(st==0){Tx('a perfect gas',276,70,ink,14,true);Tx('N molecules',276,92,wire,14,true);Tx('temperature T',276,114,red,14,true)}
// lower picture
if(st==2){Tx('before the hit',24,322,mute,12,true);AR(120,318,190,318,wire,4);Tx('+mu',200,323,wire,15,true);
 Tx('after the hit',24,360,mute,12,true);AR(190,356,120,356,red,4);Tx('\u2212mu',200,361,red,15,true);
 Tx('change = mu \u2212 (\u2212mu) = 2mu',24,408,ink,17,true);Tx('one round trip = 2l at speed u',24,440,mute,13,true)}
if(st==3){const us=[3,1.5,2.4,.8,3.2,1.9],mean=us.reduce((a,b)=>a+b)/6;Tx('u\u00b2 of six molecules (bars)',24,308,mute,12,true);
 us.forEach((u,i)=>{Bx(40,320+i*24,u*(1+.08*Math.sin(t*2+i))*60,16,wire,.55);Tx('u\u2096\u00b2'.replace('\u2096',String(i+1)),8,333+i*24,mute,10)});
 Ln(40+mean*60,314,40+mean*60,470,red,2.5,true);Tx('mean = u\u0304\u00b2 = (\u03a3u\u00b2) / N',24,494,red,14,true)}
if(st==4){Tx('no direction is special',24,308,mute,12,true);
 [['u\u0304\u00b2',wire],['v\u0304\u00b2',good],['w\u0304\u00b2',red]].forEach((q,i)=>{Tx(q[0],24,342+i*34,q[1],14,true);Bx(70,326+i*34,90,20,q[1],.55)});
 Tx('c\u0304\u00b2 = u\u0304\u00b2 + v\u0304\u00b2 + w\u0304\u00b2',24,448,ink,14,true);Bx(24,458,90,20,wire,.55);Bx(114,458,90,20,good,.55);Bx(204,458,90,20,red,.55)}
if(st>=5){Ln(GX0,GY1-10,GX0,GY0,mute,1.5);Ln(GX0,GY0,GX1,GY0,mute,1.5);
 [0,100,200,300,400].forEach(T0=>{Ln(TX(T0),GY0,TX(T0),GY0+4,mute,1);Tx(String(T0),TX(T0)-9,GY0+17,mute,11)});[0,3,6,9].forEach(e=>{Ln(GX0-4,EY(e),GX0,EY(e),mute,1);Tx(String(e),42,EY(e)+4,mute,11)});
 Tx('T (K)',452,GY0+32,mute,12);Tx('mean K.E. of a molecule (\u00d710\u207b\u00b2\u00b9 J)',10,GY1-18,mute,12);
 Ln(TX(0),EY(0),TX(400),EY(EE(400)),wire,3.5);Tx('E = (3/2) k T',TX(130),EY(EE(130))-40,wire,13,true);
 if(st==5){const T0=60+340*(.5+.5*Math.sin(t*.8));Dt(TX(T0),EY(EE(T0)),red,6);Tx('T = '+T0.toFixed(0)+' K,  E = '+EE(T0).toFixed(2)+'e-21 J',TX(150),EY(EE(150))+38,red,12,true)}
 if(st==6){Ln(TX(305),GY0,TX(305),EY(EE(305)),good,1.5,true);Ln(GX0,EY(EE(305)),TX(305),EY(EE(305)),good,1.5,true);Dt(TX(305),EY(EE(305)),red,7);Tx('305 K: 6.31e-21 J',TX(305)-120,EY(EE(305))-12,red,13,true)}}
''')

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
    css = "<style>.exq{font-family:'Times New Roman',Times,serif;font-size:17px;line-height:2.1}.exq .exr{display:flex;justify-content:space-between;gap:18px;align-items:flex-start}.exq .exb{flex:1}.exq .exl{display:inline-block;min-width:2.4em}.exq .exs{display:flex;justify-content:space-between;gap:18px;margin:4px 0 0 2.4em}.exq .exm{font-weight:700;white-space:nowrap}</style>"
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
    open(os.path.join(d, 'lesson.html'), 'w').write(s)
    add_ui.patch(k['folder'], PTR_PHY[k['folder']], SUBJ)

for k in L:
    build(k)
print(len(L), 'physics lessons built')
