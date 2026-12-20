#!/usr/bin/env python3
"""Builds the Engineering Materials lessons (one folder each under lessons/physics/) from tools/lesson_template.html.
Run from the repository root:  python3 tools/build_materials_lessons.py && python3 tools/build_materials.py
Same idea as tools/build_physics_lessons.py: each lesson = data (SOL exam-script lines, N narration, T step titles) + draw() code.
The printed question (exactly as in the exam, marks at the right) is put above the solution. Pointer targets: tools/materials_pointers.py."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import add_ui
from materials_pointers import PTR_EM
from materials_data import LESSONS as PL, Q as PQ, PAPERS as PP
SHORT = {x['id']: x['short'] for x in PP}

TPL = open(os.path.join(ROOT, 'tools', 'lesson_template.html'), newline='').read()
SUBJ, SUBJ_NAME = 'engmat', 'Engineering Materials'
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

# ================================================================ LESSON 1  (Oct 2024 Q1(a))
def arr(x0, y0, x1, y1, ex=''):
    import math
    a = math.atan2(y1 - y0, x1 - x0); h = 7
    p1 = (x1 - h * math.cos(a - .45), y1 - h * math.sin(a - .45)); p2 = (x1 - h * math.cos(a + .45), y1 - h * math.sin(a + .45))
    return '<path pathLength="1" d="M%d %dL%d %d"/><path pathLength="1" d="M%.0f %.0fL%d %dL%.0f %.0f"/>' % (x0, y0, x1, y1, p1[0], p1[1], x1, y1, p2[0], p2[1])
def tt(x, y, s): return '<text x="%d" y="%d">%s</text>' % (x, y, s)
FIG_CELL = ('<div style="text-align:center"><u>Fig. Corrosion cell in reinforced concrete</u></div>'
 '<svg class="khata" viewBox="0 0 320 170">'
 '<path pathLength="1" d="M10 20H310V150H10Z"/>'
 '<path pathLength="1" d="M10 82H310V100H10Z"/>'
 + arr(158, 91, 62, 91) + arr(162, 91, 258, 91)
 + '<path pathLength="1" d="M60 80C70 40 140 40 152 80"/>' + arr(148, 70, 152, 80)
 + '<path pathLength="1" d="M262 80C250 40 180 40 168 80"/>' + arr(172, 70, 168, 80)
 + arr(160, 100, 160, 130)
 + tt(96, 119, 'Anode') + tt(80, 131, '(film broken)') + tt(168, 128, 'Fe &rarr; Fe&sup2;&#8314; + 2e&#8315;')
 + tt(16, 114, 'Cathode') + tt(262, 114, 'Cathode')
 + tt(104, 78, 'e&#8315;') + tt(206, 78, 'e&#8315;') + tt(88, 44, 'OH&#8315;') + tt(216, 44, 'OH&#8315;')
 + tt(14, 14, 'concrete cover') + tt(160, 163, 'Steel bar') + tt(210, 14, 'moisture + O&#8322;')
 + '</svg>')
lesson(folder='corrosion-reinforcement', tag='AMIE Oct 2024 Q1(a)', marks='10 marks', topic='Corrosion and ferrocement',
 title='Corrosion of steel in concrete: causes, factors and the process (voice lesson with exam script)',
 meta='Interactive 2D lesson on corrosion: why metals rust, why prevention matters, the factors that speed it up, and how steel reinforcement in concrete loses its protective film, forms a corrosion cell, and rusts until the cover cracks and spalls. English voice teacher with the exam answer script. Based on AMIE Engineering Materials Oct 2024 Q1(a).',
 h1='Corrosion: why steel hidden inside concrete still rusts',
 real='<b>Why old bridges and jetties show brown stains, cracks and falling concrete:</b> the steel bars inside are rusting. Rust takes much more room than steel, so it pushes the concrete cover off from inside. A bar you cannot see can lose its strength silently, and then a slab, beam or pier is no longer safe. Understanding how corrosion starts is the first step to stopping it.',
 hint="Watch the cut section of a concrete beam with one steel bar. Follow the teacher's pointer to the bar, the cover and the surface. In steps 4 to 6 the picture shows what happens inside the concrete.",
 aria='Cross-section of a reinforced concrete beam with a steel bar, showing the carbonation front, the corrosion cell and rust cracking the cover',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 1(a)</div>","<u>Given:</u> corrosion of metals, and in particular of steel reinforcement in concrete.","<u>To discuss:</u> (i) causes of corrosion, (ii) importance of corrosion prevention, (iii) factors affecting the corrosion process, (iv) the process that leads to corrosion of reinforcement in concrete."],
["<u>(i) Causes of corrosion</u>","Corrosion is the gradual destruction of a metal by chemical or electrochemical reaction with its environment. A refined metal is in a high-energy state, so it tends to go back to its stable oxide (ore) form.","The main causes are:","1. Presence of moisture (electrolyte) and oxygen in contact with the metal.","2. Difference of potential on the metal surface, or between two different metals (galvanic cell), due to impurities, stress or scale.","3. Aggressive agents: chlorides (sea water, de-icing salts), carbon dioxide, sulphur gases and acids.","4. Differential aeration and stray electric currents."],
["<u>(ii) Importance of corrosion prevention</u>","1. <u>Safety:</u> loss of steel section and of bond reduces strength and can cause sudden failure of buildings, bridges and pipelines.","2. <u>Economy:</u> repair, strengthening and replacement cost many times more than prevention.","3. <u>Durability:</u> prevention increases the service life of the structure.","4. <u>Serviceability and appearance:</u> rust stains, cracks and spalling spoil the look and use.","5. <u>Conservation:</u> saves metal, energy and materials."],
["<u>(iii) Factors that affect the corrosion process</u>","1. Moisture / humidity: no electrolyte, no corrosion; more moisture speeds it up.","2. Supply of oxygen to the cathode.","3. Temperature: a higher temperature increases the reaction rate.","4. pH: acidic conditions destroy the protective film; in concrete a high pH (above about 11.5) protects the steel.","5. Chlorides, sulphates and other salts: raise the conductivity of the electrolyte and break the film.","6. Dissimilar metals (position in the galvanic series) and the ratio of cathode area to anode area.","7. Surface condition and stress of the metal.","8. For concrete: cover thickness, permeability (w/c ratio, compaction, curing), cracks and carbon dioxide."],
["<u>(iv) Corrosion of reinforcement in concrete</u>","<u>Stage 1: loss of the protective film.</u> The pore water of fresh concrete is strongly alkaline (pH 12.5 to 13.5) because of Ca(OH)<sub>2</sub>. This forms a thin passive oxide film on the steel, which stops corrosion.","The film is destroyed in two ways:","(a) <u>Carbonation.</u> CO<sub>2</sub> enters the pores and reacts with the lime:",eq("Ca(OH)<sub>2</sub> + CO<sub>2</sub> &rarr; CaCO<sub>3</sub> + H<sub>2</sub>O",1),"The pH falls below about 9, and the film is lost when the carbonation front reaches the steel.","(b) <u>Chlorides.</u> Cl<sup>&minus;</sup> ions (sea water, salty sand, admixtures) break the film locally when their content exceeds a threshold value."],
["<u>Stage 2: the corrosion cell.</u> Once the film is broken, steel, moisture and oxygen form an electrochemical cell.","At the <u>anode</u> (steel where the film is broken) iron dissolves:",eq("Fe &rarr; Fe<sup>2+</sup> + 2e<sup>&minus;</sup>",2),"The electrons flow through the steel to the <u>cathode</u> (steel where oxygen and water are available):",eq("&frac12;O<sub>2</sub> + H<sub>2</sub>O + 2e<sup>&minus;</sup> &rarr; 2OH<sup>&minus;</sup>",3),"The OH<sup>&minus;</sup> ions travel through the pore water to the anode and close the circuit. There",eq("Fe<sup>2+</sup> + 2OH<sup>&minus;</sup> &rarr; Fe(OH)<sub>2</sub>",4),"With more oxygen and water this changes to rust:",eq("4Fe(OH)<sub>2</sub> + O<sub>2</sub> + 2H<sub>2</sub>O &rarr; 4Fe(OH)<sub>3</sub> (hydrated ferric oxide, rust)",5),FIG_CELL],
["<u>Stage 3: damage to the concrete.</u> Rust occupies about 2 to 6 times the volume of the steel it came from. The concrete cover stops it from expanding, so bursting tensile stress builds up around the bar. Concrete is weak in tension, therefore:","1. Hair cracks form along the bars and rust stains appear.","2. The cracks widen and let in more water, CO<sub>2</sub> and chlorides, so corrosion becomes faster.","3. The cover delaminates and spalls off, exposing the bar.","4. Bond and steel section are lost, so the member loses strength and may fail.","<div class='box'>film lost &rarr; corrosion cell &rarr; rust expands &rarr; cracking &rarr; spalling &rarr; failure</div>","<u>Conclusion:</u> sufficient cover, dense concrete (low w/c ratio), proper compaction and curing, and crack control are the best protection of reinforcement."]
];
const N=[
"Welcome. Look at this cut through a concrete beam. The grey part is concrete, the circle is a steel bar, and the concrete between the bar and the outside surface is called the cover. Concrete and steel work together, so the steel must stay healthy for the beam to stay strong. The question has four parts. One: what are the causes of corrosion. Two: why is prevention important. Three: which factors affect corrosion. And four: how does the steel inside concrete actually corrode. We take them in this order.",
"Part one, the causes. Corrosion means a metal is slowly destroyed by reacting with its surroundings. Think of the energy diagram on the right. Iron ore is low in energy. In the furnace we put in a lot of energy and make steel, which sits high. Given a chance, steel falls back down to an oxide, and we call that rust. The chance comes from four things. Moisture and oxygen touching the metal. A difference of potential on the surface or between two metals, which makes a small battery. Aggressive agents such as chlorides, carbon dioxide and acids. And differential aeration or stray currents.",
"Part two. Why is prevention important? Watch the bar. As it rusts, its section shrinks, and the strength meter falls with it. So the first reason is safety: a weak bar can bring down a building or a bridge without warning. Second, economy: repairing or replacing is many times more costly than preventing. Third, durability: prevention gives the structure a longer life. Fourth, appearance and use, because rust stains and falling concrete are ugly and dangerous. And fifth, it saves metal, energy and materials.",
"Part three. The factors that affect the corrosion process. Moisture, because without water there is no electrolyte. Oxygen, which the cathode needs. Temperature, because heat speeds up the reaction. The pH: acid destroys the protective film, but strongly alkaline concrete protects steel. Chlorides and other salts, which make the water conduct better and break the film. Dissimilar metals and the ratio of cathode area to anode area. The surface condition and stress of the metal. And for concrete in particular, the cover thickness, the permeability, the cracks, and carbon dioxide. The more of these are present, the faster the rate bar rises.",
"Part four, the heart of the question. How does steel corrode inside concrete? It happens in three stages. Stage one: the steel loses its protection. Fresh concrete is strongly alkaline, with a pH of about thirteen, because of calcium hydroxide. This puts a thin passive film around the bar, and the bar is safe. Now watch. Carbon dioxide enters from the surface and reacts: calcium hydroxide plus carbon dioxide gives calcium carbonate plus water. The pH falls below nine. When this carbonation front reaches the bar, the film is gone. Chloride ions can also break the film, once their amount passes a threshold.",
"Stage two. Now the film is broken at one spot, and a corrosion cell forms. The broken spot is the anode, and iron dissolves: iron gives iron two plus and two electrons. The electrons run through the steel to the cathode, where oxygen and water take them: half oxygen plus water plus two electrons gives two hydroxide ions. These hydroxide ions swim through the pore water back to the anode, and the circuit is complete. At the anode, iron two plus and hydroxide make ferrous hydroxide. With more oxygen and water, that becomes ferric hydroxide, which is rust. Notice that the sketch in the answer script is drawn the same way.",
"Stage three. Rust is bulky. It takes about two to six times the volume of the steel it came from. Watch the ring grow. The cover holds it in, so a bursting tension builds up around the bar, and concrete is weak in tension. Hair cracks run along the bar. The cracks let in more water, carbon dioxide and chloride, so corrosion speeds up. Then the cover separates and falls away, which is called spalling. Bond and steel section are lost, and the member may fail. So remember the chain: film lost, cell forms, rust expands, cracks, spalls, fails. And the best protection is good cover, dense concrete with low water cement ratio, good compaction, curing and crack control."
];
const T=["Welcome: steel inside concrete","(i) Causes of corrosion","(ii) Why prevention matters","(iii) Factors that affect corrosion","(iv) 1: the protective film is lost","(iv) 2: the corrosion cell","(iv) 3: rust expands, cracks, spalls"];
const CX=260,CY=212,R=30,SY=300,BXL=40,BXR=480,BYT=60;''',
 draw=HELP + r'''const ph=v=>Math.max(0,Math.min(1,v));
c.fillStyle='rgba(150,150,150,.22)';c.fillRect(BXL,BYT,BXR-BXL,SY-BYT);
// carbonation front (step 4)
const pc=Math.min(1.25,(t*.16)%1.6),fy=SY-ph(pc)*(SY-(CY+R+6)),reached=(st==4&&pc>=1)||st>=5;
if(st==4){c.fillStyle='rgba(214,170,60,.32)';c.fillRect(BXL,fy,BXR-BXL,SY-fy);Ln(BXL,fy,BXR,fy,red,2,true);Tx('carbonation front (pH < 9)',BXL+8,fy-6,red,12,true);Tx('pH 12.5 - 13.5',BXL+8,BYT+18,good,12,true)}
c.strokeStyle=ink;c.lineWidth=3;c.strokeRect(BXL,BYT,BXR-BXL,SY-BYT);
Tx(st<=3?'cut through a reinforced concrete beam':'section of the beam',BXL,BYT-12,mute,12,true);
// the steel bar and what happens to it
const u=(t*.12)%1,loss=.5+.5*Math.sin(t*.9);
let sr=R,rust=0;
if(st==2){sr=R*(1-.45*loss);rust=R-sr}
if(st==6){sr=R-4*ph(u/.5);rust=ph(u/.5)*18}
if(st==6&&u>.45){const g=ph((u-.45)/.25);c.strokeStyle=ink;c.lineWidth=2;[[-6,-18],[6,18]].forEach(q=>{Ln(CX+q[0]*.4,CY+R+rust-2,CX+q[0]*.4+q[1]*g,CY+R+rust+(SY-CY-R-rust)*g,ink,2)});Tx('cracks',CX+34,CY+R+36,ink,12,true)}
if(st==6&&u>.75){const dy=ph((u-.75)/.25)*46,al=1-ph((u-.75)/.25)*.8;c.fillStyle=cd;c.fillRect(CX-22,CY+R+rust+6,44,SY-(CY+R+rust+6));c.globalAlpha=al;c.fillStyle='rgba(150,150,150,.5)';c.beginPath();c.moveTo(CX-14,CY+R+rust+6+dy);c.lineTo(CX+14,CY+R+rust+6+dy);c.lineTo(CX+22,SY+dy);c.lineTo(CX-22,SY+dy);c.closePath();c.fill();c.globalAlpha=1;Tx('spalling',CX+30,SY+dy-4,red,12,true)}
if(rust>0){c.fillStyle='#b5532a';c.beginPath();c.arc(CX,CY,sr+rust,0,7);c.fill()}
if(st==5){c.fillStyle='#7d8794';c.beginPath();c.arc(CX,CY,R,0,7);c.fill();c.fillStyle='rgba(200,60,40,.55)';c.beginPath();c.arc(CX,CY,R,0,Math.PI);c.fill();c.fillStyle='rgba(47,125,91,.55)';c.beginPath();c.arc(CX,CY,R,Math.PI,0);c.fill()}
else{c.fillStyle='#7d8794';c.beginPath();c.arc(CX,CY,sr,0,7);c.fill()}
c.strokeStyle=ink;c.lineWidth=2;c.beginPath();c.arc(CX,CY,sr,0,7);c.stroke();
if(st==4){c.lineWidth=3;c.setLineDash(reached?[4,5]:[]);c.strokeStyle=reached?red:good;c.beginPath();c.arc(CX,CY,R+5,0,7);c.stroke();c.setLineDash([]);Tx(reached?'film lost':'passive film',CX+R+12,CY-8,reached?red:good,12,true);
 for(let i=0;i<7;i++){const cy2=SY-((t*30+i*37)%(SY-BYT-10)),cx2=BXL+40+i*62;Dt(cx2,cy2,wire,3.5);if(i==2)Tx('Cl\u207b',cx2+6,cy2-4,wire,11,true)}
 [90,260,430].forEach(x=>{AR(x,SY+34,x,SY+6,mute,2)});Tx('CO\u2082, Cl\u207b, O\u2082, water from outside',300,SY+26,mute,12,true)}
Tx('steel bar',CX-sr-62,CY+4,ink,12,true);if(st<=2||st==3)Tx('cover',CX+34,CY+R+26,mute,12,true);
if(st<=1){Ln(CX,CY+R,CX,SY,mute,1.5,true);Tx('exposed surface',BXL+8,SY-8,mute,12,true)}
// ---- step 5: cell
if(st==5){Tx('anode',CX-78,CY+R+18,red,13,true);Tx('cathode',CX-30,CY-R-14,good,13,true);Tx('O\u2082 + H\u2082O',CX+60,CY-R-18,good,12,true);
 for(let i=0;i<3;i++){const e=((t*.6+i/3)%1);Dt(CX-10,CY+R-8-e*(2*R-16),wire,3.5)}Tx('e\u207b',CX-24,CY+4,'#fff',12,true);
 for(let i=0;i<3;i++){const e=((t*.5+i/3)%1),a=-Math.PI/2+e*Math.PI;Dt(CX+(R+16)*Math.cos(a),CY+(R+16)*Math.sin(a),good,4)}Tx('OH\u207b',CX+R+22,CY-4,good,12,true);
 for(let i=0;i<3;i++){const e=((t*.4+i/3)%1);Dt(CX+e*8,CY+R+6+e*40,red,4.5)}Tx('Fe\u00b2\u207a',CX+14,CY+R+34,red,12,true)}
// ---- lower picture
const lo=(s,x,y,col,sz)=>Tx(s,x,y,col,sz||13,true);
if(st==0){lo('Concrete protects steel in two ways:',24,350,ink,14);lo('1. the cover keeps water and air away',24,376,mute);lo('2. its high alkalinity protects the steel surface',24,400,mute);lo('What can go wrong? Corrosion of the steel bar.',24,440,red,14);Tx('(follow the pointer: bar, cover, surface)',24,470,mute,12)}
if(st==1){['1. moisture + oxygen','2. potential difference, impurities','3. chlorides, CO\u2082, acids','4. differential aeration, stray current'].forEach((s,i)=>lo(s,24,364+i*30,i==0?red:ink));
 const ex=392;Ln(ex,372,ex,486,mute,1,true);lo('energy',ex-8,356,mute,12);Ln(ex-40,380,ex+60,380,wire,5);lo('steel (high energy)',ex-52,372,wire,12);Ln(ex-40,480,ex+60,480,good,5);lo('iron ore / rust',ex-46,502,good,12);
 const e=(t*.35)%1,by=380+e*96;AR(ex+74,390,ex+74,470,red,3);Dt(ex+10,by,red,7);lo('falls back',ex+8,436,red,12)}
if(st==2){const left=(sr/R)*(sr/R);lo('strength left in the bar',24,350,ink,14);Bx(24,362,300,20,good,.25);Bx(24,362,300*left,20,good,.6);lo(Math.round(left*100)+' %',334,378,good,14);
 ['safety: weak bar, sudden failure','economy: repair costs far more','durability: longer service life','appearance: stains, cracks, spalling','resources: saves metal and energy'].forEach((s,i)=>lo((i+1)+'. '+s,24,412+i*24,i==0?red:ink,12.5))}
if(st==3){const F=['moisture','oxygen','temperature','pH of the pore water','chlorides, salts','dissimilar metals','surface, stress','cover, w/c, cracks, CO\u2082'];F.forEach((s,i)=>lo((i+1)+'. '+s,i<4?24:262,356+(i%4)*26,i==0?red:ink,12.5));
 lo('corrosion rate',24,478,ink,13);const r=.25+.7*ph((t*.25)%1.2);Bx(140,464,340,18,red,.18);Bx(140,464,340*r,18,red,.65)}
if(st==4){lo('pH of the concrete around the steel',24,372,ink,14);const gx0=24,gx1=496,gy=390;for(let i=0;i<48;i++){const v=i/47;c.fillStyle='hsl('+(120-v*110)+',60%,52%)';c.fillRect(gx0+i*(gx1-gx0)/48,gy,(gx1-gx0)/48+1,16)}
 lo('13',gx0,gy+34,good,12);lo('9',gx0+(gx1-gx0)*.5,gy+34,wire,12);lo('7',gx1-8,gy+34,red,12);const pHv=13-4*ph(pc),mx=gx0+(13-pHv)/6*(gx1-gx0);Ln(mx,gy-6,mx,gy+22,ink,3);lo('pH '+pHv.toFixed(1),mx-24,gy-12,ink,12);
 lo('CO\u2082 + Ca(OH)\u2082 \u2192 CaCO\u2083 + H\u2082O',24,466,red,14);lo('chlorides above a threshold also break the film',24,492,wire,13)}
if(st==5){lo('Anode:   Fe \u2192 Fe\u00b2\u207a + 2e\u207b',24,358,red,14);lo('Cathode: \u00bdO\u2082 + H\u2082O + 2e\u207b \u2192 2OH\u207b',24,388,good,14);lo('Fe\u00b2\u207a + 2OH\u207b \u2192 Fe(OH)\u2082',24,424,ink,14);lo('\u2192 Fe(OH)\u2083  = rust',24,452,wire,14);lo('electrons flow in the steel, ions flow in the pore water',24,486,mute,12.5)}
if(st==6){lo('volume of steel = 1',24,352,ink,13);Bx(24,360,60,18,mute,.4);lo('volume of rust = 2 to 6',24,404,red,13);const w=60*(2+4*(.5+.5*Math.sin(t*.9)));Bx(24,412,w,18,red,.55);
 lo('film lost \u2192 cell \u2192 rust expands',24,468,ink,13);lo('\u2192 cracks \u2192 spalling \u2192 failure',24,490,red,13)}
''')

import json
L[-1]['data'] = L[-1]['data'].replace('FIG_CELL', json.dumps(FIG_CELL))

# ================================================================ LESSON 2  (Oct 2024 Q1(b))
import math
def _c(cx, cy, r): return '<circle pathLength="1" cx="%.1f" cy="%.1f" r="%.1f"/>' % (cx, cy, r)
def _p(d): return '<path pathLength="1" d="%s"/>' % d
def _shakes():
    o = ''
    names = ['Heart', 'Star', 'Cup', 'Ring', 'Radial']
    for i, n in enumerate(names):
        cx, cy, r = 36 + 68 * i, 42, 27
        o += _c(cx, cy, r) + _c(cx, cy, 2)
        if i == 0: o += _p('M%.0f %dH%.0f' % (cx - 21, cy, cx + 21))
        if i == 1: o += _p('M%d %dL%d %d' % (cx, cy, cx, cy - 23)) + _p('M%d %dL%.0f %.0f' % (cx, cy, cx + 20, cy + 11.5)) + _p('M%d %dL%.0f %.0f' % (cx, cy, cx - 20, cy + 11.5))
        if i == 2: o += _p('M%.1f %.1fA16 16 0 0 1 %.1f %.1f' % (cx - 15, cy - 5.5, cx + 15, cy - 5.5))
        if i == 3: o += _c(cx, cy, 16)
        if i == 4:
            for a in range(8):
                t = math.radians(a * 45); o += _p('M%.1f %.1fL%.1f %.1f' % (cx + 27 * math.cos(t), cy + 27 * math.sin(t), cx + 17 * math.cos(t), cy + 17 * math.sin(t)))
        o += tt(cx - 15, 84, n) + tt(cx - 14, 96, 'shake')
    return o
FIG_SHAKES = '<div style="text-align:center"><u>Fig. Types of shakes (cross-section of a log)</u></div><svg class="khata" viewBox="0 0 350 102">' + _shakes() + '</svg>'
lesson(folder='timber-defects-preservation', tag='AMIE Oct 2024 Q1(b)', marks='10 marks', topic='Timber',
 title='Timber: shakes, knots, rind gall and methods of preservation (voice lesson with exam script)',
 meta='Interactive 2D lesson on timber: heart, star, cup, ring and radial shakes, live and dead knots, rind gall, why timber rots, and the preservation methods: brushing, dipping, steeping, charring, hot and cold process, pressure process and sap displacement. English voice teacher with the exam answer script. Based on AMIE Engineering Materials Oct 2024 Q1(b).',
 h1='Timber: defects that weaken it, and treatments that make it last',
 real='<b>Why a wooden door frame cracks, a plank has dark round patches, and fence posts rot at the ground level:</b> timber is a natural material that grows, shrinks and is eaten by fungi and insects. A builder must know which defects make a piece unsafe, and how to treat good timber so that it lasts for decades in a roof, a door or a bridge.',
 hint="Watch the log, the plank and the tanks. Follow the teacher's pointer. In step 2 the log shows each type of shake in turn.",
 aria='A log cross-section showing shakes, a plank with knots, a trunk with a rind gall, and tanks and a pressure cylinder for timber preservation',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 1(b)</div>","<u>Given:</u> timber used in construction.","<u>To describe:</u> (i) shakes, (ii) knots and (iii) rind gall defects in timber, and (iv) the methods used for preservation of timber."],
["<u>(i) Shakes</u>","Shakes are cracks or splits that separate the wood fibres along the grain, partly or wholly along the length of a log. They are caused by shrinkage of the interior, frost, heat, strong winds or uneven drying.","1. <u>Heart shake:</u> a crack from the pith outwards along the medullary rays, due to shrinkage of the heartwood of an over-mature tree.","2. <u>Star shake:</u> several heart shakes radiating from the pith, wider at the bark; due to severe heat or frost.","3. <u>Cup shake:</u> a curved split between two annual rings, running part way round the section; due to uneven growth or strong winds.","4. <u>Ring shake:</u> a cup shake that runs completely round, so one annual ring separates from the next.","5. <u>Radial shake:</u> fine cracks running from the bark towards the pith, due to rapid drying of the surface.","<u>Effects:</u> the strength is reduced, water enters and rots the timber, and shaken timber is unfit for beams or good-class work.",FIG_SHAKES],
["<u>(ii) Knots</u>","A knot is the base of a branch that has been enclosed by the growth of the trunk. Its fibres run at an angle to the fibres of the trunk, so the grain is disturbed around it.","1. <u>Live (tight) knot:</u> the branch was alive when it was enclosed; its fibres are intergrown with the surrounding wood.","2. <u>Dead (loose) knot:</u> the branch was dead, so the knot is held only by pressure; it may fall out and leave a hole.","3. Other forms are the pin knot (very small), the spike knot (a branch cut lengthwise) and the decayed knot.","<u>Effects:</u> the strength is reduced, especially in tension and in the bending zones of a beam; the timber is hard to saw and plane; loose knots decay and fall out. Small tight knots are allowed in low-grade work."],
["<u>(iii) Rind gall</u>","A rind gall is a curved swelling or abnormal growth on the trunk. It is formed where a branch has been cut off or broken, or the tree has been injured: new wood grows over the wound, but the bark (rind) remains enclosed in it.","When the log is converted into planks, it shows as a curved cavity or ring of bark inside the timber.","<u>Effects:</u> the annual rings are broken and the enclosed bark makes a weak plane, so the timber may split or decay there. The defective portion is cut out before use."],
["<u>(iv) Preservation of timber</u>","Timber is attacked by fungi (dry rot, wet rot), insects (termites, borers), marine borers and fire. Preservation means treating timber with chemicals (preservatives) to prolong its life.","<u>A good preservative</u> is toxic to fungi and insects, penetrates deeply, is not washed out, does not corrode fixings, is safe to handle and is economical.","<u>Types of preservative:</u> (a) oils: creosote, coal tar; (b) water-borne salts: copper sulphate, zinc chloride, sodium fluoride, copper-chrome-arsenic; (c) organic solvents: pentachlorophenol.","Timber must be well seasoned before treatment."],
["<u>Methods of preservation</u>","1. <u>Brushing or spraying:</u> two or three coats of tar, creosote or paint are applied; cheap, but only the surface is protected.","2. <u>Dipping:</u> the timber is dipped into the preservative for a short time.","3. <u>Steeping:</u> the timber is soaked in a tank of preservative solution (copper sulphate, zinc chloride) for several days; penetration is better.","4. <u>Charring:</u> the surface of the lower part of posts and piles to be buried is burnt to a layer of carbon, which fungi do not attack."],
["5. <u>Hot and cold process:</u> the timber is heated for some hours in a preservative bath at about 90 to 100 &deg;C, then moved to a cold bath of preservative. As it cools, the air and vapour inside contract and the preservative is sucked deep into the wood.","6. <u>Pressure process</u> (the most effective): the timber is put in a closed steel cylinder, preservative is pumped in and a pressure of about 1 MPa is applied until the required amount has been absorbed.","(a) Full-cell (Bethell) process: a vacuum is applied first, so the preservative fills all the cells.","(b) Empty-cell (Lowry, Rueping) process: no initial vacuum; the preservative coats the cell walls and the excess is drawn out, which saves preservative.","7. <u>Sap displacement (Boucherie):</u> preservative is fed into the butt end of a freshly felled log and pushes the sap out at the other end.","<div class='box'>Pressure process: deepest and most uniform penetration</div>","<u>Conclusion:</u> defects are avoided by careful selection and seasoning, and seasoned sound timber is preserved by a method suited to its use."]
];
const N=[
"Welcome. This is a log cut across, like the end of a tree trunk. In the middle is the pith. Around it is the darker heartwood, then the lighter sapwood, and outside, the bark. The rings you see are annual rings, one for each year of growth. Next to it is a plank sawn from such a log. The question has two parts. First, three defects of timber: shakes, knots and rind gall. Second, the methods used to preserve timber. Let us take them one by one.",
"Part i, the shakes. A shake is a crack that separates the fibres along the grain. Watch the log: the red line shows each type in turn. A heart shake is a crack from the pith outwards, caused by shrinkage of the heartwood of an old tree. A star shake is several heart shakes meeting at the pith, wider at the bark, caused by heat or frost. A cup shake is a curved split between two annual rings, going part way round. A ring shake is the same, but all the way round, so one ring comes loose from the next. And radial shakes are fine cracks from the bark inwards, caused by quick drying. All shakes reduce strength and let water in.",
"Part ii, the knots. A knot is the base of a branch that the trunk has grown around. Look at the plank. The grain lines bend around the knot, because its fibres run in a different direction. On the left is a live or tight knot: the branch was alive, and its fibres are joined to the wood. On the right is a dead or loose knot: the branch was dead, so it is held only by pressure, and it can fall out. Knots reduce strength, mostly where the beam is in tension or bending, and they make sawing and planing hard.",
"Part iii, the rind gall. Look at the trunk. Here a branch was cut off or broken, and the tree was wounded. The tree grows new wood over the wound, but the bark, which is called the rind, is caught inside. That makes a curved swelling on the outside, called a rind gall. On the right, the log is cut open. See how the annual rings bend around a pocket of bark. This is a weak plane, so the timber may split or rot there, and the defective part is cut out before use.",
"Part iv, preservation. Why preserve timber? Look at the plank. Fungi grow on it and cause dry rot and wet rot. Insects such as termites and borers tunnel through it. In water, marine borers attack it, and of course, timber burns. Preservation means treating the timber with chemicals to make it last. A good preservative kills fungi and insects, goes deep, does not wash out, does not corrode nails and bolts, and is safe and cheap. The types are oils like creosote and coal tar, water borne salts like copper sulphate and zinc chloride, and solvent types like pentachlorophenol. The timber must first be well seasoned.",
"Now the methods. First, the simple surface methods. One: brushing or spraying, two or three coats of tar, creosote or paint. It is cheap, but protects only the surface. Two: dipping, a short dip into the preservative. Three: steeping, which means soaking in a tank for several days, so penetration is better. Four: charring. The end of a post to be buried is burnt to a layer of carbon, and fungi do not attack carbon. These methods are cheap, but the protection is shallow.",
"Now the deep methods. Five: the hot and cold process. The timber is heated in the hot bath for some hours. The air inside expands and escapes. Then it moves to the cold bath. As it cools, the air contracts, and the preservative is sucked deep inside. Six: the pressure process, the best of all. The timber is put in a closed cylinder. In the full cell or Bethell process, a vacuum comes first, then the preservative is pumped in under about one megapascal. In the empty cell or Lowry and Rueping process, there is no first vacuum, and the extra liquid is drawn out later, which saves preservative. Seven: sap displacement, called the Boucherie process. Preservative is fed into the end of a fresh log and pushes the sap out of the other end. Remember: pressure gives the deepest and most uniform treatment."
];
const T=["Welcome: log and plank","(i) Shakes","(ii) Knots","(iii) Rind gall","(iv) 1: why and what to use","(iv) 2: surface methods","(iv) 3: deep methods"];
const LX=130,LY=185,LR=100;''',
 draw=HELP + r'''const ph=v=>Math.max(0,Math.min(1,v)),tri=v=>{v=v%2;if(v<0)v+=2;return v<1?v:2-v};
const wood='#e8c98f',heart='#c79a5b',bark='#8a5a33',dk='#5a3a1c';
const lo=(s,x,y,col,sz)=>Tx(s,x,y,col,sz||13,true);
const tree=(cx,cy,r)=>{c.fillStyle=bark;c.beginPath();c.arc(cx,cy,r,0,7);c.fill();c.fillStyle=wood;c.beginPath();c.arc(cx,cy,r-9,0,7);c.fill();c.fillStyle=heart;c.beginPath();c.arc(cx,cy,r*.6,0,7);c.fill();
 c.strokeStyle='rgba(90,55,25,.5)';c.lineWidth=1;for(let k=1;k<9;k++){c.beginPath();c.arc(cx,cy,(r-9)*k/9,0,7);c.stroke()}c.fillStyle=dk;c.beginPath();c.arc(cx,cy,3,0,7);c.fill()};
const plank=(x,y,w,h)=>{c.fillStyle=wood;c.fillRect(x,y,w,h);c.strokeStyle=dk;c.lineWidth=2;c.strokeRect(x,y,w,h)};
if(st==0){tree(LX,LY,LR);lo('log, cut across',LX-45,LY-LR-12,mute,12);
 lo('pith',LX-10,LY+18,dk,11);lo('heartwood',LX-76,LY-30,dk,11);lo('sapwood',LX+36,LY-62,dk,11);lo('bark',LX+LR-30,LY+LR-4,'#fff',11);
 plank(290,120,200,70);for(let i=1;i<6;i++){c.strokeStyle='rgba(90,55,25,.45)';c.lineWidth=1;c.beginPath();c.moveTo(290,120+i*11.6);c.lineTo(490,120+i*11.6);c.stroke()}lo('plank sawn from the log',296,212,mute,12);
 lo('Timber is a natural material.',24,350,ink,14);lo('(i) defects: shakes, knots, rind gall',24,382,mute);lo('(ii) preservation: methods that make it last',24,408,mute);lo('Annual rings show one year of growth each.',24,450,wire,13)}
if(st==1){tree(LX,LY,LR);const k=Math.floor(t/2.4)%5;c.strokeStyle=red;c.lineWidth=4;c.lineCap='round';
 if(k==0){Ln(LX-62,LY,LX+62,LY,red,4)}
 if(k==1){[-90,30,150].forEach(a=>{const r=a*Math.PI/180;Ln(LX,LY,LX+80*Math.cos(r),LY+80*Math.sin(r),red,4)})}
 if(k==2){c.beginPath();c.arc(LX,LY,58,3.5,5.9);c.stroke()}
 if(k==3){c.beginPath();c.arc(LX,LY,58,0,7);c.stroke()}
 if(k==4){for(let i=0;i<10;i++){const r=i*Math.PI/5;Ln(LX+(LR-10)*Math.cos(r),LY+(LR-10)*Math.sin(r),LX+(LR-46)*Math.cos(r),LY+(LR-46)*Math.sin(r),red,3)}}
 c.lineCap='butt';const NM=['heart shake','star shake','cup shake','ring shake','radial shake'];NM.forEach((s,i)=>lo((i+1)+'. '+s,290,100+i*30,i==k?red:mute,i==k?15:13));
 const DS=[['crack from the pith outwards, along the rays','cause: shrinkage of heartwood in an old tree'],['several heart shakes meeting at the pith, wider at the bark','cause: severe heat or frost'],['curved split between two annual rings, part way round','cause: uneven growth, strong winds'],['the cup shake goes right round: one ring comes loose','cause: as cup shake, more severe'],['fine cracks from the bark towards the centre','cause: rapid drying of the surface']];
 lo(NM[k],24,352,red,15);lo(DS[k][0],24,380,ink,13);lo(DS[k][1],24,406,mute,13);lo('effect: strength falls, water enters, timber rots',24,470,wire,13)}
if(st==2){plank(40,120,440,140);const kx=[170,380],ky=[190,175];
 for(let y=130;y<=250;y+=12){c.strokeStyle='rgba(90,55,25,.55)';c.lineWidth=1.2;c.beginPath();for(let x=40;x<=480;x+=4){let yy=y;kx.forEach((q,j)=>{const s=Math.sign(y-ky[j])||1;yy+=s*30*Math.exp(-Math.pow((x-q)/55,2))*Math.exp(-Math.pow((y-ky[j])/42,2))});x==40?c.moveTo(x,yy):c.lineTo(x,yy)}c.stroke()}
 c.fillStyle=dk;c.beginPath();c.ellipse(170,190,22,15,0,0,7);c.fill();lo('live (tight) knot',100,276,ink,12);
 c.fillStyle=dk;c.beginPath();c.ellipse(380,175,22,15,0,0,7);c.fill();const fall=(t*.5)%1;c.fillStyle=wood;c.beginPath();c.ellipse(380,175,13,8,0,0,7);c.fill();c.strokeStyle='#000';c.lineWidth=1;c.stroke();
 c.fillStyle=dk;c.beginPath();c.arc(380+3*fall,175+fall*70,6,0,7);c.fill();lo('dead (loose) knot: may fall out',310,276,red,12);
 [240,300,360].forEach(x=>AR(x,70,x,112,red,3));lo('load',380,92,red,12);const pu=.55+.45*Math.sin(t*3);c.strokeStyle=red;c.globalAlpha=pu;c.lineWidth=2;c.setLineDash([5,4]);c.beginPath();c.ellipse(170,190,40,30,0,0,7);c.stroke();c.setLineDash([]);c.globalAlpha=1;lo('weak zone',138,150,red,12);
 lo('A knot is a branch base inside the trunk.',24,330,ink,14);lo('The grain bends around it: strength is lost.',24,358,mute);lo('worst in the tension and bending zones of a beam',24,384,mute);lo('also: hard to saw, loose knots decay and fall out',24,410,mute);lo('other forms: pin, spike and decayed knots',24,452,wire,13)}
if(st==3){c.fillStyle=heart;c.fillRect(90,70,100,240);c.strokeStyle=bark;c.lineWidth=9;c.beginPath();c.moveTo(90,70);c.lineTo(90,310);c.moveTo(190,70);c.lineTo(190,310);c.stroke();
 for(let i=1;i<5;i++){c.strokeStyle='rgba(90,55,25,.4)';c.lineWidth=1;c.beginPath();c.moveTo(90+i*20,70);c.lineTo(90+i*20,310);c.stroke()}
 const g=3*Math.sin(t*2);c.fillStyle=bark;c.beginPath();c.ellipse(192,190,26+g,36+g,0,0,7);c.fill();c.strokeStyle='#3d2410';c.lineWidth=2;for(let i=1;i<4;i++){c.beginPath();c.ellipse(192,190,26-i*6+g,36-i*8+g,0,0,7);c.stroke()}
 lo('branch cut here',200,122,mute,12);Dt(190,134,dk,4);lo('rind gall (swelling)',216,194,red,12);
 c.save();c.beginPath();c.rect(300,90,200,210);c.clip();c.fillStyle=wood;c.fillRect(300,90,200,210);for(let k=1;k<9;k++){c.strokeStyle='rgba(90,55,25,.5)';c.lineWidth=1.3;c.beginPath();c.ellipse(400,195,22+k*13,34+k*13,0,0,7);c.stroke()}c.fillStyle='#6b4220';c.beginPath();c.ellipse(400,195,22,34,0,0,7);c.fill();c.restore();c.strokeStyle=dk;c.lineWidth=2;c.strokeRect(300,90,200,210);
 lo('log cut open',350,80,mute,12);lo('bark enclosed',340,200,'#fff',12);
 lo('A branch was cut or broken: a wound.',24,350,ink,14);lo('New wood grows over it, the bark is caught inside.',24,378,mute);lo('The annual rings are broken: a weak plane.',24,404,mute);lo('The defective portion is cut out before use.',24,448,wire,13)}
if(st==4){plank(40,120,230,50);for(let i=0;i<3;i++){const r=9+7*(.5+.5*Math.sin(t*1.5+i*2));c.fillStyle='rgba(90,120,70,.65)';c.beginPath();c.arc(80+i*75,145,r,0,7);c.fill()}lo('fungi: dry rot, wet rot',44,190,'#3a6b3a',12);
 for(let i=0;i<5;i++){Dt(46+((t*38+i*47)%214),128+(i%3)*14,red,3.5)}lo('termites, borers',150,112,red,12);
 c.strokeStyle=good;c.lineWidth=3;c.setLineDash([6,4]);c.strokeRect(34,114,242,62);c.setLineDash([]);lo('preservative layer protects',44,214,good,12);
 ['fungi (dry rot, wet rot)','insects (termites, borers)','marine borers in water','fire'].forEach((s,i)=>lo('enemy '+(i+1)+': '+s,300,130+i*26,i<2?red:mute,12));
 lo('Preservative types:',24,300,ink,14);lo('oils: creosote, coal tar',24,328,mute);lo('water-borne salts: copper sulphate, zinc chloride',24,352,mute);lo('solvents: pentachlorophenol',24,376,mute);lo('Seasoned timber only. Good preservative: toxic, deep,',24,416,wire,13);lo('permanent, non-corrosive, safe, cheap.',24,438,wire,13)}
if(st==5){lo('brushing / spraying',30,84,ink,12);plank(30,150,130,34);const bx=50+90*tri(t*.5);c.fillStyle='rgba(60,30,10,.5)';c.fillRect(30,150,bx-30+8,34);c.fillStyle=red;c.fillRect(bx,120,14,26);c.fillStyle=dk;c.fillRect(bx-3,146,20,8);
 lo('dipping / steeping',196,84,ink,12);c.strokeStyle=ink;c.lineWidth=3;c.strokeRect(196,170,130,110);c.fillStyle='rgba(60,100,160,.45)';c.fillRect(197,196,128,83);const py=100+60*(.5+.5*Math.sin(t*1.2));c.fillStyle=wood;c.fillRect(246,py,26,110);c.strokeStyle=dk;c.lineWidth=2;c.strokeRect(246,py,26,110);lo('tank',250,300,mute,12);
 lo('charring',394,84,ink,12);c.fillStyle='rgba(120,80,40,.55)';c.fillRect(350,230,150,70);c.fillStyle=wood;c.fillRect(402,110,28,190);c.fillStyle='#222';c.fillRect(402,200,28,100);c.strokeStyle=dk;c.lineWidth=2;c.strokeRect(402,110,28,190);
 for(let i=0;i<3;i++){const fl=6*Math.sin(t*9+i*2);c.fillStyle=i==1?'#f7a334':'#e0462b';c.beginPath();c.moveTo(404+i*10,200);c.lineTo(409+i*10,176+fl);c.lineTo(414+i*10,200);c.fill()}lo('ground level',440,270,mute,11);
 lo('1. brushing, spraying: 2-3 coats, surface only',24,350,ink,13);lo('2. dipping: a short dip in the preservative',24,376,ink,13);lo('3. steeping: soak for days, better penetration',24,402,ink,13);lo('4. charring: carbon layer on buried ends',24,428,ink,13);lo('cheap methods, but the protection is shallow',24,470,wire,13)}
if(st==6){lo('hot bath',30,84,red,12);c.strokeStyle=ink;c.lineWidth=3;c.strokeRect(30,150,110,100);c.fillStyle='rgba(220,110,40,.45)';c.fillRect(31,172,108,77);c.fillStyle=wood;c.fillRect(66,128,24,86);for(let i=0;i<5;i++){const b=((t*40+i*17)%70);Dt(40+i*20,246-b,'rgba(255,255,255,.8)',2.5)}
 lo('90-100 \u00b0C',44,268,red,12);AR(146,200,172,200,mute,3);lo('cold bath',176,84,wire,12);c.strokeStyle=ink;c.lineWidth=3;c.strokeRect(176,150,110,100);c.fillStyle='rgba(60,100,160,.45)';c.fillRect(177,172,108,77);c.fillStyle=wood;c.fillRect(212,128,24,86);lo('sucks in',200,268,good,12);
 lo('pressure cylinder',330,84,ink,12);c.strokeStyle=ink;c.lineWidth=4;c.strokeRect(318,150,180,100);const cyc=(t*.25)%1.3,lvl=ph((cyc-.3)/.6);c.fillStyle='rgba(60,100,160,.5)';c.fillRect(320,250-98*lvl,176,98*lvl);c.fillStyle=wood;c.fillRect(340,194,136,22);c.strokeStyle=dk;c.lineWidth=2;c.strokeRect(340,194,136,22);
 const gx=408,gy=120;c.strokeStyle=ink;c.lineWidth=2;c.fillStyle=cd;c.beginPath();c.arc(gx,gy,26,0,7);c.fill();c.stroke();Ln(gx,146,gx,150,ink,3);const ang=cyc<.3?-.9:(-.9+2.7*ph((cyc-.3)/.9));Ln(gx,gy,gx+22*Math.sin(ang),gy-22*Math.cos(ang),red,3);lo(cyc<.3?'vacuum':(cyc<.9?'filling':'~ 1 MPa'),gx-22,gy+46,red,11);
 lo('5. hot and cold: air contracts, liquid is sucked in',24,330,ink,13);lo('6. pressure: vacuum, fill, press (about 1 MPa)',24,356,ink,13);lo('   full-cell (Bethell), empty-cell (Lowry, Rueping)',24,380,mute,12);lo('7. sap displacement (Boucherie): sap pushed out',24,410,ink,13);lo('Pressure process: deepest, most uniform.',24,466,good,14)}
''')
L[-1]['data'] = L[-1]['data'].replace('FIG_SHAKES', json.dumps(FIG_SHAKES))

# ================================================================ LESSON 3  (Oct 2024 Q2(a))
FIG_REPAIR = ('<div style="text-align:center"><u>Fig. Repair of a spalled slab with ferrocement (section)</u></div><svg class="khata" viewBox="0 0 330 150">'
 '<path pathLength="1" d="M10 20H320V90H10Z"/>' '<path pathLength="1" d="M110 90V70H220V90"/>'
 '<circle pathLength="1" cx="130" cy="64" r="4"/><circle pathLength="1" cx="165" cy="64" r="4"/><circle pathLength="1" cx="200" cy="64" r="4"/>'
 '<path pathLength="1" d="M104 98L120 92L136 98L152 92L168 98L184 92L200 98L216 92L226 98"/>'
 '<path pathLength="1" d="M104 98L104 78M226 98L226 78"/>'
 '<path pathLength="1" d="M100 104H230V90"/>'
 + tt(16, 14, 'Sound concrete slab') + tt(236, 70, 'spalled zone') + tt(120, 124, '2-3 layers of mesh') + tt(236, 112, 'cement mortar') + tt(40, 112, 'pins') + tt(120, 140, '(mortar covers the mesh)') + tt(94, 60, 'bar')
 + '</svg>')
lesson(folder='ferrocement-slab-repair', tag='AMIE Oct 2024 Q2(a)', marks='10 marks', topic='Corrosion and ferrocement',
 title='Ferrocement: advantages and repair of a spalled slab (voice lesson with exam script)',
 meta='Interactive 2D lesson on ferrocement: what it is, its advantages, and the steps of repairing a concrete slab with spalling using ferrocement. English voice teacher with the exam answer script. Based on AMIE Engineering Materials Oct 2024 Q2(a).',
 h1='Ferrocement: a thin, tough patch for a damaged slab',
 real='<b>Why the soffit of an old balcony or roof slab loses chunks of concrete and shows rusty bars:</b> the steel inside has corroded and pushed the cover off (spalling). A neat, quick and light repair is to patch the area with ferrocement: closely spaced wire mesh buried in rich cement mortar.',
 hint="Watch the slab section. Follow the teacher's pointer to the spalled zone, the bars and the mesh. Press Next to move through the repair steps.",
 aria='Section of a concrete slab with a spalled cavity being cleaned, coated, covered with wire mesh and filled with cement mortar',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 2(a)</div>","<u>Given:</u> ferrocement, and a concrete slab with spalling.","<u>To write:</u> (i) advantages of ferrocement, (ii) the process of repairing the spalled slab with ferrocement, with neat sketches.","<u>Ferrocement</u> is a thin composite of rich cement mortar (sand : cement about 2 : 1, w/c about 0.4) reinforced with several closely spaced layers of small-diameter wire mesh, with or without skeletal steel."],
["<u>(i) Advantages of ferrocement</u>","1. Thin and light, so the dead load is small.","2. Closely spaced mesh controls cracking and gives high tensile strength.","3. Tough: good impact and fatigue resistance.","4. Almost any shape can be made, with little or no formwork.","5. Cheap materials and no highly skilled labour are needed.","6. Water-tight, fire-resistant and durable with low maintenance.","7. Quick to apply, so very suitable for repair work."],
["<u>(ii) Repair of a spalled slab</u>","1. <u>Remove the damaged concrete.</u> Chip off the loose and cracked concrete up to sound concrete, with square edges and a little extra depth around the exposed bars.","2. <u>Clean the steel.</u> Remove rust from the bars by wire brushing or sand blasting, and replace badly corroded bars.","3. <u>Protect the steel.</u> Apply an anti-corrosive coat (zinc-rich or epoxy primer) on the bars.","4. <u>Prepare the surface.</u> Wash the cavity with clean water and keep it damp but with no free water."],
["5. <u>Bonding coat.</u> Brush a cement slurry (or epoxy bonding agent) on the concrete surface.","6. <u>Fix the mesh.</u> Anchor two or three layers of wire mesh (welded or chicken mesh) to the sound concrete with pins or nails, keeping them taut and overlapped at joints, with a small gap between layers."],
["7. <u>Apply the mortar.</u> Plaster 1 : 2 cement mortar (w/c about 0.4) in layers, pressing it through the mesh so that every layer is fully covered and no void remains. Finish flush with the slab.","8. <u>Cure.</u> Keep the patch continuously wet for at least 7 days.",FIG_REPAIR,"<div class='box'>chip, clean, coat steel, bond, mesh, mortar, cure</div>","<u>Conclusion:</u> the ferrocement patch restores the cover and the surface, and protects the steel from further corrosion."]
];
const N=[
"Welcome. Ferrocement is a thin composite. It has rich cement mortar, made from about two parts sand to one part cement, and inside it are several layers of small wire mesh, packed closely together. Look at the slab in the picture. Its lower face has lost some concrete, which is called spalling. The question asks two things: the advantages of ferrocement, and how to repair this spalled slab with it. We start with the advantages.",
"The advantages. First, a ferrocement layer is thin and light, so it adds little dead load. Second, the closely spaced mesh controls cracks and gives good tensile strength. Third, it is tough, with good impact resistance. Fourth, you can make almost any shape, with little or no formwork. Fifth, the materials are cheap and the work needs no highly skilled labour. Sixth, it is watertight, fire resistant and durable. And seventh, it is fast, which is why it suits repair work.",
"Now the repair. Step one: remove the damaged concrete. Chip back to sound concrete, with square edges. Watch the bars: they are covered with rust. Step two: clean the steel, by wire brushing or sand blasting, and replace any bar that is badly corroded. Step three: protect the steel with an anti corrosive coat. You can see the bars turn blue. Step four: wash the cavity with clean water, and keep it damp, without free water on the surface.",
"Step five: a bonding coat. Brush a cement slurry on the concrete so the new mortar sticks. Step six: fix the mesh. Pin two or three layers of wire mesh to the sound concrete. Keep them tight and overlap them at the joints, leaving a small gap between layers, so that mortar can pass between them. See the zigzag lines held by pins at both edges.",
"Step seven: the mortar. Plaster a rich mortar, one part cement to two parts sand, with a water cement ratio of about point four. Press it through the mesh in layers, so no voids remain, and finish flush with the slab. Watch the cavity fill. Step eight: curing. Keep the patch wet for at least seven days. In the exam, draw the neat sketch shown on the right, with the labels. Remember the chain: chip, clean, coat steel, bond, mesh, mortar, cure."
];
const T=["Welcome: what is ferrocement","(i) Advantages","(ii) 1: remove, clean, protect steel","(ii) 2: bonding coat and mesh","(ii) 3: mortar and curing"];
const SX0=40,SX1=480,SY0=90,SY1=230,CX0=190,CX1=350;''',
 draw=HELP + r'''const ph=v=>Math.max(0,Math.min(1,v)),lo=(s,x,y,col,sz)=>Tx(s,x,y,col,sz||13,true);
const mortar=st==4?ph((t*.25)%1.3):0;
c.fillStyle='rgba(150,150,150,.3)';c.fillRect(SX0,SY0,SX1-SX0,SY1-SY0);
if(st>=0&&st<4||mortar<1){c.fillStyle=cd;c.fillRect(CX0,SY1-34,CX1-CX0,34);c.fillStyle='rgba(60,40,20,.25)';c.fillRect(CX0,SY1-34,CX1-CX0,34)}
if(st==4){c.fillStyle='#b9b4a8';c.fillRect(CX0,SY1-34*mortar,CX1-CX0,34*mortar)}
c.strokeStyle=ink;c.lineWidth=3;c.strokeRect(SX0,SY0,SX1-SX0,SY1-SY0);
const col=st<=2?(st==2?[ '#b5532a','#7d8794','#2f6fd0'][Math.min(2,Math.floor((t*.5)%3))]:'#b5532a'):'#2f6fd0';
[210,250,290,330].forEach(x=>{c.fillStyle=(st==0||st==1)?'#7d8794':col;c.beginPath();c.arc(x,SY1-26,6,0,7);c.fill()});
if(st==0||st==1)[60,100,140,400,440].forEach(x=>{c.fillStyle='#7d8794';c.beginPath();c.arc(x,SY1-26,6,0,7);c.fill()});
if(st>=3){c.strokeStyle=wire;c.lineWidth=2;[8,16].forEach(o=>{c.beginPath();for(let x=CX0-10;x<=CX1+10;x+=16){const y=SY1-34+o+(((x-CX0)/16|0)%2?-5:5);x==CX0-10?c.moveTo(x,y):c.lineTo(x,y)}c.stroke()});[CX0-14,CX1+14].forEach(x=>{Ln(x,SY1-36,x,SY1-12,ink,3);Dt(x,SY1-36,ink,3)})}
if(st==3){c.strokeStyle='rgba(47,125,91,.8)';c.lineWidth=3;c.setLineDash([6,4]);c.strokeRect(CX0,SY1-34,CX1-CX0,34);c.setLineDash([]);lo('bonding coat',CX0+30,SY1+20,good,12)}
if(st==2){const w=(t*70)%140;Dt(CX0+10+w,SY1-48,red,3);lo('chipping / cleaning',CX0,SY0+30,red,12)}
lo('slab (section)',SX0,SY0-10,mute,12);lo('spalled zone',CX0+40,SY1+20,red,12);
if(st==0||st==1){lo('ferrocement = mesh layers + rich mortar',24,330,ink,14);c.strokeStyle=wire;c.lineWidth=1.5;for(let i=0;i<4;i++){c.beginPath();c.moveTo(300,270+i*12);c.lineTo(490,270+i*12);c.stroke()}for(let i=0;i<=12;i++){c.beginPath();c.moveTo(300+i*16,270);c.lineTo(300+i*16,306);c.stroke()}lo('closely spaced mesh',330,330,wire,12)}
if(st==0){lo('mortar: sand : cement about 2 : 1, w/c about 0.4',24,360,mute);lo('The slab has lost cover concrete: spalling.',24,404,red,13);lo('Repair it with ferrocement.',24,430,ink,13)}
if(st==1)['thin and light','mesh controls cracks, high tensile strength','tough, good impact resistance','any shape, little formwork','cheap, low skill','watertight, fireproof, durable, quick repair'].forEach((s,i)=>lo((i+1)+'. '+s,24,380+i*22,i==5?good:ink,12.5));
if(st==2){['1. chip off loose concrete to sound concrete','2. clean the bars: wire brush / sand blast','3. anti-corrosive coat on the steel','4. wash, keep damp (no free water)'].forEach((s,i)=>lo(s,24,340+i*28,ink,13));lo('bars: rust \u2192 clean \u2192 coated',24,470,wire,13)}
if(st==3){['5. bonding coat: cement slurry or epoxy','6. two or three layers of wire mesh,','   pinned to sound concrete, taut, overlapped','   small gap between the layers'].forEach((s,i)=>lo(s,24,340+i*28,ink,13))}
if(st==4){['7. mortar 1 : 2, w/c about 0.4, pressed through','   the mesh in layers, finish flush','8. cure: keep wet for at least 7 days'].forEach((s,i)=>lo(s,24,340+i*28,ink,13));lo(mortar>=1?'patch complete':'filling the cavity...',24,470,good,14)}
''')
L[-1]['data'] = L[-1]['data'].replace('FIG_REPAIR', json.dumps(FIG_REPAIR))

# ================================================================ LESSON 4  (Oct 2024 Q2(b) = Apr 2023 Q4(b))
lesson(folder='concrete-strength-factors', tag='AMIE Oct 2024 Q2(b) / Apr 2023 Q4(b)', marks='10 marks', topic='Concrete: workability and strength',
 title='Strength of concrete: effect of age, curing and water/cement ratio (voice lesson with exam script)',
 meta='Interactive 2D lesson on how the age of concrete, curing and the water/cement ratio affect its compressive strength, with graphs. English voice teacher with the exam answer script. Based on AMIE Engineering Materials Oct 2024 Q2(b) and Apr 2023 Q4(b).',
 h1='Strength of concrete: time, moisture and water',
 real='<b>Why a slab is not loaded on the day it is cast, why a column is kept wet after the formwork is removed, and why site workers must not add extra water:</b> concrete gets its strength slowly, only while it has water to react with the cement. The three controls are its age, its curing and its water/cement ratio.',
 hint="Follow the graphs. Step 2 shows strength against age, step 3 compares well-cured and badly cured concrete, and step 4 shows strength against the w/c ratio.",
 aria='Graphs of concrete strength against age, curing condition and water cement ratio',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 2(b)</div>","<u>Given:</u> strength of concrete (compressive strength, normally tested at 28 days).","<u>To discuss:</u> the effect of (i) age, (ii) curing and (iii) water/cement ratio on the strength of concrete.","Strength comes from the hydration of cement. Hydration needs water, time and a suitable temperature, and the strength depends on the porosity of the hardened paste."],
["<u>(i) Effect of age</u>","1. Strength increases with age as hydration continues, quickly at first and then slowly.","2. Approximate strength of ordinary Portland cement concrete, as a part of the 28-day strength: 3 days about 40 %, 7 days about 65 %, 14 days about 90 %, 28 days 100 %.","3. If moisture is available, the gain continues for months or years, so the 28-day value is taken as the standard.","4. Rapid hardening cement gains strength faster; low heat or composite cement more slowly."],
["<u>(ii) Effect of curing</u>","Curing means keeping the concrete moist (and at a suitable temperature) for some time after placing, so that hydration can go on.","1. Well cured concrete gains full strength, density and durability.","2. If it dries early, hydration stops, strength stays low, and shrinkage cracks and a porous surface result.","3. Methods: ponding, covering with wet gunny bags or sand, sprinkling, membrane curing compounds; for at least 7 days (10 days or more for blended cement or in hot weather).","4. Higher temperature speeds early strength gain but may reduce the later strength; freezing damages fresh concrete."],
["<u>(iii) Effect of water/cement ratio</u>","1. Abrams' law: strength decreases as the w/c ratio increases, f<sub>c</sub> = A / B<sup>(w/c)</sup>.","2. Extra water, which is more than that needed for hydration (about w/c 0.25 to 0.38), leaves capillary pores when it evaporates; more pores mean less strength.","3. Typical values (ACI table, non-air-entrained): w/c 0.38 gives 45 MPa, 0.47 gives 35 MPa, 0.61 gives 25 MPa, 0.79 gives 15 MPa.","4. A w/c ratio that is too low makes the mix hard to compact; air voids then reduce the strength, so a proper workability is needed (use a plasticizer).","<div class='box'>strength rises with age and curing, and falls as w/c rises</div>","<u>Conclusion:</u> for the required strength use a low w/c ratio, full compaction and at least 7 days of moist curing."]
];
const N=[
"Welcome. Concrete gains its strength from the hydration of cement. The cement reacts with water, and the products fill the space, so strength depends on time, on keeping the water in, and on how much water was there at the start. The question asks about three factors. First, the age of the concrete. Second, curing. Third, the water cement ratio. Let us look at each graph.",
"Part one, age. Watch the curve. At three days the concrete has about forty percent of its twenty eight day strength. At seven days, about sixty five percent. At fourteen days, about ninety percent. And at twenty eight days, one hundred percent, which is why we test at twenty eight days. If moisture is available, the gain slowly continues for months. Rapid hardening cement gains strength faster, and low heat or composite cement gains it more slowly.",
"Part two, curing. Curing means keeping the concrete moist after placing, so that hydration can continue. Compare the two curves. The green curve is concrete that is cured, and it keeps gaining. The red curve is concrete that is allowed to dry: hydration stops, and the strength stays low. Drying also causes shrinkage cracks and a weak surface. We cure by ponding, wet gunny bags, sprinkling, or curing compounds, for at least seven days, and longer for blended cement or hot weather.",
"Part three, the water cement ratio. This is Abrams law: the more water per cement, the lower the strength. Look at the points. From the ACI table, a ratio of point three eight gives forty five megapascals. Point four seven gives thirty five. Point six one gives twenty five. And point seven nine gives only fifteen. The extra water leaves pores when it dries out. But if the ratio is too low, the mix cannot be compacted, voids remain, and the strength falls again, so we use a plasticizer to keep it workable.",
"To finish, remember the three controls. Strength rises with age, rises with good curing, and falls as the water cement ratio rises. In the exam, write each factor with its reason and one or two numbers, as in the answer script. For the best concrete: low water cement ratio, full compaction, and at least seven days of moist curing."
];
const T=["Welcome: how concrete gains strength","(i) Effect of age","(ii) Effect of curing","(iii) Effect of water/cement ratio","Summary"];
const GX0=70,GX1=480,GY0=300,GY1=70;''',
 draw=HELP + r'''const ph=v=>Math.max(0,Math.min(1,v)),lo=(s,x,y,col,sz)=>Tx(s,x,y,col,sz||13,true);
const axes=(xl,yl)=>{Ln(GX0,GY0,GX1,GY0,ink,2);Ln(GX0,GY0,GX0,GY1-10,ink,2);lo(xl,GX1-150,GY0+30,mute,12);lo(yl,GX0-50,GY1-20,mute,12)};
const curve=(pts,col,x0,x1,y0,y1,prog)=>{const n=Math.max(1,Math.floor(pts.length*prog)),s=pts.length*prog;c.strokeStyle=col;c.lineWidth=3;c.beginPath();for(let i=0;i<pts.length;i++){const X=GX0+(pts[i][0]-x0)/(x1-x0)*(GX1-GX0),Y=GY0-(pts[i][1]-y0)/(y1-y0)*(GY0-GY1);if(i>s)break;i?c.lineTo(X,Y):c.moveTo(X,Y)}c.stroke();pts.forEach((p,i)=>{if(i<=s)Dt(GX0+(p[0]-x0)/(x1-x0)*(GX1-GX0),GY0-(p[1]-y0)/(y1-y0)*(GY0-GY1),col,4.5)})};
const pg=ph((t*.35)%1.4);
if(st==0){c.fillStyle='rgba(150,150,150,.4)';c.fillRect(200,90,120,170);c.strokeStyle=ink;c.lineWidth=3;c.strokeRect(200,90,120,170);lo('concrete cylinder',200,80,mute,12);lo('cement + water \u2192 hydration \u2192 strength',24,330,ink,14);lo('1. age   2. curing   3. water/cement ratio',24,362,mute,14)}
if(st==1){axes('age (days)','% of 28-day strength');[0,7,14,21,28].forEach(d=>{lo(''+d,GX0+d/28*(GX1-GX0)-6,GY0+16,mute,11)});[0,50,100].forEach(v=>lo(''+v,GX0-30,GY0-v/100*(GY0-GY1)+4,mute,11));curve([[0,0],[3,40],[7,65],[14,90],[28,100]],good,0,28,0,100,pg);
 lo('3 d: 40 %',GX0+60,GY0-92,ink,12);lo('7 d: 65 %',GX0+130,GY0-140,ink,12);lo('14 d: 90 %',GX0+215,GY0-190,ink,12);lo('28 d: 100 %',GX1-90,GY0-212,ink,12);lo('Strength rises with age, fast then slowly.',24,360,ink,14);lo('28 days is the standard test age.',24,388,mute,13)}
if(st==2){axes('age (days)','strength');curve([[0,0],[3,40],[7,65],[14,90],[28,100]],good,0,28,0,100,pg);curve([[0,0],[3,35],[7,50],[14,54],[28,56]],red,0,28,0,100,pg);lo('well cured: keeps gaining',GX0+160,GY0-215,good,12);lo('dried early: hydration stops (shape illustrative)',GX0+30,GY0-90,red,12);
 lo('Curing = keeping concrete moist after placing.',24,360,ink,14);lo('methods: ponding, wet gunny bags, sprinkling, compounds',24,388,mute,12.5);lo('at least 7 days (10 for blended cement or hot weather)',24,412,mute,12.5)}
if(st==3){axes('water/cement ratio','compressive strength, MPa');[0.4,0.5,0.6,0.7,0.8].forEach(v=>lo(v.toFixed(1),GX0+(v-.35)/.5*(GX1-GX0)-10,GY0+16,mute,11));[15,30,45].forEach(v=>lo(''+v,GX0-26,GY0-(v-10)/40*(GY0-GY1)+4,mute,11));
 curve([[.38,45],[.42,40],[.47,35],[.54,30],[.61,25],[.69,20],[.79,15]],wire,.35,.85,10,50,pg);lo('values from the ACI table (non-air-entrained)',GX0+60,GY1-2,mute,12);
 lo('lower w/c \u2192 fewer pores \u2192 higher strength',24,360,ink,14);lo('too low: poor compaction, voids, strength falls',24,388,red,13)}
if(st==4){['strength rises with age','strength rises with good curing','strength falls as w/c rises'].forEach((s,i)=>{lo((i+1)+'. '+s,24,120+i*44,i==2?red:good,16)});lo('best concrete: low w/c, full compaction,',24,300,ink,14);lo('at least 7 days of moist curing',24,326,ink,14)}
''')

# ================================================================ LESSON 5  (Oct 2024 Q3(a))
FIG_HYD = ('<div style="text-align:center"><u>Fig. Rate of strength gain of the cement compounds (illustrative)</u></div><svg class="khata" viewBox="0 0 330 150">'
 '<path pathLength="1" d="M30 12V120H310"/>'
 '<path pathLength="1" d="M30 120C45 70 80 48 300 36"/><path pathLength="1" d="M30 120C100 117 150 96 300 50"/><path pathLength="1" d="M30 120C40 108 60 104 300 102"/><path pathLength="1" d="M30 120C50 114 80 110 300 108"/>'
 + tt(236, 30, 'C&#8323;S') + tt(236, 44, 'C&#8322;S') + tt(270, 98, 'C&#8323;A') + tt(262, 118, 'C&#8324;AF')
 + tt(4, 10, 'Strength') + tt(40, 136, '1 d') + tt(100, 136, '3 d') + tt(160, 136, '7 d') + tt(222, 136, '28 d') + tt(280, 136, '90 d')
 + '</svg>')
lesson(folder='cement-compounds', tag='AMIE Oct 2024 Q3(a)', marks='10 marks', topic='Cement, lime and hydration',
 title='Portland cement compounds C3S, C2S, C3A, C4AF: functions and hydration rate (voice lesson with exam script)',
 meta='Interactive 2D lesson on the four main compounds of Portland cement, what each one does, their heat of hydration and how fast each gains strength, with the exam sketch of hydration rate. English voice teacher with the exam answer script. Based on AMIE Engineering Materials Oct 2024 Q3(a).',
 h1='Four compounds in cement, four different jobs',
 real='<b>Why a cement for a dam is different from a cement for an emergency road repair:</b> the same four compounds are present in both, but in different proportions. One gives early strength, one gives later strength, one gives a flash of heat, and one gives colour. Knowing each job lets us choose the right cement.',
 hint="Watch the bar of compounds first, then the strength curves. The sketch in the answer script is the one to draw in the exam.",
 aria='Bar of cement compounds, strength gain curves and heat of hydration bars for C3S, C2S, C3A and C4AF',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 3(a)</div>","<u>Given:</u> the main compounds of Portland cement: C<sub>3</sub>S, C<sub>2</sub>S, C<sub>3</sub>A and C<sub>4</sub>AF (Bogue compounds).","<u>To explain:</u> the function of each compound, with neat sketches of the rate of hydration."],
["<u>1. Tricalcium silicate, C<sub>3</sub>S (alite, about 40 to 50 %)</u>","Hydrates rapidly, sets and hardens in a few hours. It gives the early strength (up to about 7 days) and most of the 28-day strength. Heat of hydration is high (about 500 J/g).","<u>2. Dicalcium silicate, C<sub>2</sub>S (belite, about 20 to 30 %)</u>","Hydrates slowly. It gives little early strength but the later strength (after about 7 days, up to a year). Heat is low (about 260 J/g) and it gives better resistance to chemical attack."],
["<u>3. Tricalcium aluminate, C<sub>3</sub>A (about 5 to 11 %)</u>","Reacts immediately with water and causes flash set unless gypsum is added. It gives very little strength, the highest heat of hydration (about 870 J/g) and poor sulphate resistance. It acts as a flux, helping the formation of clinker in the kiln.","<u>4. Tetracalcium aluminoferrite, C<sub>4</sub>AF (about 8 to 13 %)</u>","Hydrates quickly but adds very little strength. It gives the grey colour, has a moderate heat (about 420 J/g) and also acts as a flux which lowers the burning temperature."],
["<u>Rate of hydration</u>","Order of the rate of reaction: C<sub>3</sub>A &gt; C<sub>3</sub>S &gt; C<sub>4</sub>AF &gt; C<sub>2</sub>S.","Order of contribution to strength: early, C<sub>3</sub>S; later, C<sub>2</sub>S; C<sub>3</sub>A and C<sub>4</sub>AF very little.",FIG_HYD],
["<div class='box'>C<sub>3</sub>S early strength &middot; C<sub>2</sub>S later strength &middot; C<sub>3</sub>A heat and flash set &middot; C<sub>4</sub>AF colour and flux</div>","<u>Conclusion:</u> rapid hardening cement has more C<sub>3</sub>S, low heat cement has more C<sub>2</sub>S and less C<sub>3</sub>A, and sulphate resisting cement has a very low C<sub>3</sub>A."]
];
const N=[
"Welcome. Cement powder is made of four main compounds, formed in the kiln. Look at the bar. About half is tricalcium silicate, written C three S. About a quarter is dicalcium silicate, C two S. Then tricalcium aluminate, C three A, and tetracalcium aluminoferrite, C four A F. Each one reacts with water at its own speed, gives its own strength and its own heat. Let us see what each one does.",
"The two silicates give the strength. C three S, called alite, hydrates fast. It sets and hardens in a few hours, gives the early strength up to about seven days, and most of the twenty eight day strength. Its heat is high, about five hundred joules per gram. C two S, called belite, is slow. It gives little early strength but keeps gaining after seven days, up to a year. Its heat is low, about two hundred sixty, and it resists chemical attack better.",
"Now the two aluminates. C three A reacts at once with water and would cause flash set, so we add gypsum. It adds almost no strength, gives the highest heat, about eight hundred seventy, and is weak against sulphates. In the kiln, it helps as a flux. C four A F also hydrates quickly, adds little strength, and has medium heat. It gives cement its grey colour, and it is also a flux. Look at the heat bars on the picture.",
"Part two of the question: the sketch of hydration rate. Watch the curves. The red C three S curve climbs fast. The blue C two S curve starts slowly, and then catches up at later ages. C three A and C four A F stay low. In the exam, draw axes with age in days and strength, and draw these four curves with labels, as in the answer script. The order of speed is C three A, C three S, C four A F, and last C two S.",
"To finish. C three S gives early strength. C two S gives later strength. C three A gives heat and flash set. C four A F gives colour and flux. So rapid hardening cement has more C three S. Low heat cement has more C two S and less C three A. And sulphate resisting cement has very little C three A."
];
const T=["Welcome: four compounds","C3S and C2S: strength","C3A and C4AF","Rate of hydration: the sketch","Summary"];
const GX0=70,GX1=480,GY0=300,GY1=70;''',
 draw=HELP + r'''const ph=v=>Math.max(0,Math.min(1,v)),lo=(s,x,y,col,sz)=>Tx(s,x,y,col,sz||13,true);
const CO=['#c0392b','#2f6fd0','#d49a1a','#6b7280'],NM=['C\u2083S','C\u2082S','C\u2083A','C\u2084AF'];
const axes=()=>{Ln(GX0,GY0,GX1,GY0,ink,2);Ln(GX0,GY0,GX0,GY1-10,ink,2);['1 d','3 d','7 d','28 d','90 d'].forEach((s,i)=>lo(s,GX0+i*(GX1-GX0)/4-8,GY0+18,mute,11));lo('age',GX1-30,GY0+36,mute,12);lo('strength (illustrative)',GX0-40,GY1-18,mute,12)};
const D=[[[0,25],[1,45],[2,60],[3,75],[4,80]],[[0,2],[1,6],[2,12],[3,35],[4,75]],[[0,8],[1,12],[2,14],[3,15],[4,15]],[[0,6],[1,9],[2,12],[3,14],[4,14]]];
const pg=ph((t*.3)%1.4);
const cv=(k)=>{const p=D[k],s=(p.length-1)*pg;c.strokeStyle=CO[k];c.lineWidth=3;c.beginPath();for(let i=0;i<p.length;i++){if(i>s+.001)break;const X=GX0+p[i][0]*(GX1-GX0)/4,Y=GY0-p[i][1]/100*(GY0-GY1);i?c.lineTo(X,Y):c.moveTo(X,Y)}c.stroke();const e=Math.min(p.length-1,Math.floor(s));lo(NM[k],GX0+p[e][0]*(GX1-GX0)/4+6,GY0-p[e][1]/100*(GY0-GY1)-6,CO[k],12)};
const heat=()=>{const H=[500,260,870,420];lo('heat of hydration, J/g (about)',24,346,ink,13);H.forEach((v,i)=>{lo(NM[i],24,376+i*26,CO[i],12);Bx(80,364+i*26,300*v/900,16,CO[i],.7);lo(''+v,86+300*v/900,377+i*26,ink,12)})};
if(st==0){const P=[50,25,10,10,5],NN=[NM[0],NM[1],NM[2],NM[3],'gypsum, others'],CC=[CO[0],CO[1],CO[2],CO[3],'#b5b0a4'];let x=40;P.forEach((v,i)=>{const w=440*v/100*ph(pg*1.6);Bx(x,150,w,70,CC[i],.8);if(w>40)lo(NN[i],x+6,190,'#fff',13);x+=440*v/100});lo('Portland cement clinker (about, by mass)',40,136,mute,12);
 lo('C\u2083S about 50 %   C\u2082S about 25 %',24,290,ink,13);lo('C\u2083A about 10 %   C\u2084AF about 10 %',24,316,ink,13);lo('C = CaO, S = SiO\u2082, A = Al\u2082O\u2083, F = Fe\u2082O\u2083',24,366,wire,13);lo('Each compound: its own speed, strength, heat.',24,420,mute,13)}
if(st==1){axes();cv(0);cv(1);lo('C\u2083S: fast, early strength, heat about 500 J/g',24,346,CO[0],13);lo('C\u2082S: slow, later strength, heat about 260 J/g',24,372,CO[1],13);lo('C\u2082S also resists chemical attack better.',24,400,mute,13)}
if(st==2){axes();cv(2);cv(3);heat();lo('gypsum stops the flash set of C\u2083A',300,420,red,12)}
if(st==3){axes();[0,1,2,3].forEach(cv);lo('speed: C\u2083A > C\u2083S > C\u2084AF > C\u2082S',24,346,ink,14);lo('early strength: C\u2083S',24,376,CO[0],13);lo('later strength: C\u2082S',24,400,CO[1],13);lo('C\u2083A, C\u2084AF: very little strength',24,424,mute,13)}
if(st==4){[['C\u2083S','early strength'],['C\u2082S','later strength'],['C\u2083A','heat, flash set'],['C\u2084AF','colour, flux']].forEach((r,i)=>{Bx(40,100+i*52,70,34,CO[i],.8);lo(r[0],50,123+i*52,'#fff',14);lo(r[1],126,123+i*52,ink,15)});lo('rapid hardening: more C\u2083S',24,350,ink,13);lo('low heat: more C\u2082S, less C\u2083A',24,376,ink,13);lo('sulphate resisting: very low C\u2083A',24,402,ink,13)}
''')
L[-1]['data'] = L[-1]['data'].replace('FIG_HYD', json.dumps(FIG_HYD))

# ================================================================ LESSON 6  (Oct 2024 Q3(b) + Apr 2023 Q1(b))
lesson(folder='cement-types-compared', tag='AMIE Oct 2024 Q3(b) / Apr 2023 Q1(b)', marks='10 marks (Oct 2024) / 8 marks (Apr 2023)', topic='Cement, lime and hydration',
 title='Types of cement compared: PCC and OPC, rapid hardening and quick setting, high early strength, low heat (voice lesson with exam script)',
 meta='Interactive 2D lesson comparing Portland composite cement with OPC, rapid hardening with quick setting cement, high early strength cement with OPC, and low heat of hydration cement with OPC. English voice teacher with the exam answer script. Based on AMIE Engineering Materials Oct 2024 Q3(b) and Apr 2023 Q1(b).',
 h1='Which cement for which job: four comparisons',
 real='<b>Why a dam uses a different cement from a precast factory, and why a repair under flowing water cannot use ordinary cement:</b> cements differ in composition, fineness and speed. A dam needs little heat, a precast yard needs fast strength, an underwater plug needs fast setting, and a general building can use the cheaper composite cement.',
 hint="Each step compares two cements. Look at the bars and curves first, then read the points in the answer script.",
 aria='Bars and graphs comparing composition, setting time, strength gain and heat of different Portland cements',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 3(b) (Oct 2024) and 1(b) (Apr 2023)</div>","<u>To differentiate:</u> Oct 2024: (i) Portland composite cement (PCC) and ordinary Portland cement (OPC); (ii) rapid hardening cement and quick setting cement. Apr 2023: (i) high early strength cement and OPC; (ii) low heat of hydration cement and OPC."],
["<u>(i) PCC and OPC</u>","1. <u>Composition:</u> OPC is clinker and gypsum only. PCC is clinker and gypsum ground together with two or more mineral additions (fly ash, slag, limestone), commonly about 20 to 35 %.","2. <u>Early strength:</u> OPC higher; PCC lower at early age, but it catches up and gives equal or higher long-term strength.","3. <u>Heat of hydration:</u> higher in OPC, lower in PCC.","4. <u>Durability:</u> PCC is more resistant to sulphates and chlorides, and gives a denser, less permeable concrete.","5. <u>Setting and curing:</u> PCC sets a little slower and needs longer curing.","6. <u>Cost and environment:</u> PCC is cheaper and gives less CO<sub>2</sub> per tonne."],
["<u>(ii) Rapid hardening cement and quick setting cement</u>","1. <u>Meaning:</u> rapid hardening gains strength quickly, but it sets in the normal time. Quick setting sets very quickly.","2. <u>Setting time:</u> rapid hardening: initial set not less than 30 minutes, final set within 10 hours. Quick setting: initial set about 5 minutes and final set within about 30 minutes.","3. <u>Composition:</u> rapid hardening has more C<sub>3</sub>S and is ground finer. Quick setting has less gypsum and a little aluminium sulphate or alkali carbonate, and is ground finer.","4. <u>Strength:</u> the 3-day strength of rapid hardening cement is about the 7-day strength of OPC. Quick setting cement has no special early strength.","5. <u>Uses:</u> rapid hardening: early removal of formwork, road repair, precast work, cold weather. Quick setting: concreting under water or in running water, grouting, anchoring; it must be placed within a few minutes."],
["<u>(i) High early strength cement and OPC</u> (Apr 2023)","1. High early strength cement has more C<sub>3</sub>S (about 55 to 60 %) and is ground finer (greater surface area) than OPC.","2. It gains in 3 days the strength that OPC reaches in 7 days.","3. Its heat of hydration is higher, so it is not used for mass concrete.","4. It allows earlier removal of formwork and shorter curing; it is costlier than OPC."],
["<u>(ii) Low heat of hydration cement and OPC</u> (Apr 2023)","1. Low heat cement has more C<sub>2</sub>S (about 40 to 45 %) and less C<sub>3</sub>S and C<sub>3</sub>A (C<sub>3</sub>A not more than 6 %) than OPC.","2. Its heat of hydration is limited to about 275 J/g at 7 days and 315 J/g at 28 days; OPC gives more.","3. Its early strength is lower, but the long-term strength is the same.","4. It is used in mass concrete such as dams, to avoid thermal cracking. It also has better sulphate resistance and is ground a little coarser.","<div class='box'>OPC: balanced &middot; PCC: cheap, durable &middot; RHC/HESC: fast strength &middot; QSC: fast set &middot; LHC: low heat</div>"]
];
const N=[
"Welcome. Cement can be made for different jobs, and the question asks us to differentiate between pairs of cements. In the October paper: Portland composite cement against ordinary Portland cement, and rapid hardening against quick setting. In the April paper: high early strength against ordinary, and low heat against ordinary. We take them one after another, and in each, we compare composition, strength, heat, and use.",
"First, composite cement against ordinary Portland cement. Look at the bars. OPC is almost all clinker, with about five percent gypsum. In composite cement, part of the clinker is replaced by mineral additions such as fly ash, slag or limestone, about twenty to thirty five percent. So composite cement has lower heat, a slower start, then equal or higher long term strength. It resists sulphates and chlorides better, gives denser concrete, needs longer curing, and is cheaper and greener. See the strength curves cross at later age.",
"Second, rapid hardening against quick setting. Students often mix these up, so read the names carefully. Rapid hardening gains strength fast, but its setting time is normal, at least thirty minutes initial set. Its three day strength equals the seven day strength of OPC. Quick setting cement sets in about five minutes and finishes in about thirty. Look at the time bars. That is useful for underwater concreting and grouting, but you must place it very quickly.",
"Third, high early strength cement against OPC, which was asked in April. It is the same idea as rapid hardening. More C three S, around fifty five to sixty percent, and finer grinding. In three days it reaches what OPC reaches in seven. The curve is above OPC at early ages. It gives higher heat, so it is not for mass concrete, and it costs more. It allows early removal of formwork.",
"Fourth, low heat cement against OPC. Low heat cement has more C two S, and less C three S and C three A. Its heat of hydration is limited to about two hundred seventy five joules per gram at seven days. Look at the temperature curves inside a thick block. OPC peaks high, and the temperature difference cracks the concrete. Low heat cement gives a lower peak. So it is used in dams. Its early strength is lower, but later strength is the same. Remember: OPC balanced, composite cheap and durable, rapid hardening fast strength, quick setting fast set, low heat for mass concrete."
];
const T=["Welcome: four comparisons","(i) PCC and OPC","(ii) Rapid hardening and quick setting","High early strength and OPC","Low heat cement and OPC"];
const GX0=70,GX1=480,GY0=300,GY1=70;''',
 draw=HELP + r'''const ph=v=>Math.max(0,Math.min(1,v)),lo=(s,x,y,col,sz)=>Tx(s,x,y,col,sz||13,true);
let gt=st==1?175:GY1;const pg=ph((t*.3)%1.4),CA='#c0392b',CB='#2f6fd0';
const axes=(xl,yl)=>{Ln(GX0,GY0,GX1,GY0,ink,2);Ln(GX0,GY0,GX0,gt-10,ink,2);lo(xl,GX1-80,GY0+30,mute,12);lo(yl,GX0-50,gt-20,mute,12)};
const cv=(f,col,n)=>{c.strokeStyle=col;c.lineWidth=3;c.beginPath();const m=Math.floor(60*pg);for(let i=0;i<=m;i++){const x=i/60,X=GX0+x*(GX1-GX0),Y=GY0-f(x)*(GY0-gt);i?c.lineTo(X,Y):c.moveTo(X,Y)}c.stroke()};
const seg=(x,y,w,col,txt)=>{Bx(x,y,w,34,col,.8);if(txt)lo(txt,x+6,y+22,'#fff',12)};
if(st==0){['1. PCC (composite) vs OPC','2. rapid hardening vs quick setting','3. high early strength vs OPC','4. low heat of hydration vs OPC'].forEach((s,i)=>lo(s,24,130+i*50,i<2?ink:wire,16));lo('Oct 2024: 1 and 2     Apr 2023: 3 and 4',24,360,mute,13)}
if(st==1){lo('OPC',40,28,CA,14);seg(40,34,330*.95*ph(pg*1.5),CA,'clinker');seg(40+330*.95,34,330*.05,'#888','');lo('PCC',40,92,CB,14);seg(40,98,330*.7*ph(pg*1.5),CB,'clinker');seg(40+330*.7,98,330*.25*ph(pg*1.5),'#2f9d6b','fly ash, slag, limestone');seg(40+330*.95,98,330*.05,'#888','');lo('gypsum',40+330*.95-14,150,mute,11);
 axes('age','strength');cv(x=>.9*(1-Math.exp(-4.5*x))*.55+.4*x*x,CA);cv(x=>.9*(1-Math.exp(-3*x))*.45+.45*x*x+.05*x,CB);lo('OPC',GX1-30,gt+30,CA,12);lo('PCC: lower early, catches up',GX1-190,gt+62,CB,12);
 ['lower heat','more durable (sulphates, chlorides)','longer curing, cheaper, less CO\u2082'].forEach((s,i)=>lo('PCC: '+s,24,372+i*24,ink,12.5))}
if(st==2){lo('setting time (minutes)',24,92,ink,13);lo('OPC / rapid hardening: initial \u2265 30, final \u2264 600',24,120,CA,12.5);Bx(24,128,452*ph(pg*1.5)*.3,16,CA,.3);Bx(24+452*.3*.05,128,452*ph(pg*1.5)*.95,16,CA,.7);
 lo('quick setting: initial about 5, final about 30',24,180,CB,12.5);Bx(24,188,452*.05*ph(pg*1.5),16,CB,.9);lo('(on the same scale: 600 minutes = full width)',24,224,mute,11);
 lo('rapid hardening: strength fast, setting normal',24,300,ink,13.5);lo('3-day strength about the 7-day strength of OPC',24,326,mute,12.5);lo('quick setting: sets in minutes, no early strength',24,364,ink,13.5);lo('use: underwater, running water, grouting',24,390,mute,12.5);lo('rapid hardening: formwork removal, road repair',24,416,mute,12.5)}
if(st==3){axes('age','strength');cv(x=>.85*(1-Math.exp(-4*x)),CA);cv(x=>.98*(1-Math.exp(-7*x)),CB);lo('OPC',GX1-40,GY1+50,CA,12);lo('high early strength',GX1-130,GY1+14,CB,12);
 ['more C\u2083S (55-60 %), finer grinding','3 d strength \u2248 7 d strength of OPC','higher heat: not for mass concrete','early formwork removal, costlier'].forEach((s,i)=>lo((i+1)+'. '+s,24,346+i*26,ink,13))}
if(st==4){axes('time after placing','temperature in a thick block');cv(x=>.9*Math.exp(-Math.pow((x-.25)/.2,2))*.95+.08,CA);cv(x=>.5*Math.exp(-Math.pow((x-.3)/.25,2))+.08,CB);lo('OPC: high peak, thermal cracks',GX0+120,GY1+8,CA,12);lo('low heat cement: lower peak',GX0+170,GY0-110,CB,12);
 ['more C\u2082S, less C\u2083S and C\u2083A (\u2264 6 %)','heat about 275 J/g (7 d), 315 J/g (28 d)','lower early strength, same long-term strength','mass concrete: dams, thick rafts'].forEach((s,i)=>lo((i+1)+'. '+s,24,346+i*26,ink,13))}
''')

# ================================================================ LESSON 7  (Oct 2024 Q4(a))
import materials_data as MD
_rows = [['50', '100', '100', '100', '100.00', '0.00'], ['38', '100', '100', '100', '100.00', '0.00'], ['25', '95', '100', '98', '98.17', '1.83'], ['19', '89', '55', '88', '77.17', '22.83'],
         ['9.5', '50', '15', '60', '43.33', '56.67'], ['4.76', '10', '5', '32', '19.33', '80.67'], ['2.36', '2', '2', '10', '6.00', '94.00'], ['1.18', '2', '0', '6', '3.33', '96.67'],
         ['0.6', '0', '0', '2', '1.00', '99.00'], ['0.3', '0', '0', '0', '0.00', '100.00'], ['0.15 (pan)', '-', '-', '-', '0.00', '100.00']]
TBL_BLEND = MD.tbl(['Sieve (mm)', 'A', 'B', 'C', 'Combined % passing', 'Cumulative % retained'], _rows)
lesson(folder='blended-aggregate-fm-cc-cu', tag='AMIE Oct 2024 Q4(a)', marks='10 marks', topic='Aggregates and gradation',
 title='Blended aggregate 2:4:6: combined gradation, fineness modulus, Cc and Cu (voice lesson with worked calculation)',
 meta='Interactive 2D lesson solving a blended aggregate problem: combined percent passing of three aggregates mixed 2:4:6, fineness modulus, D10, D30, D60, coefficient of uniformity and coefficient of curvature, with the gradation curve. English voice teacher with the exam answer script. Based on AMIE Engineering Materials Oct 2024 Q4(a).',
 h1='Blending three aggregates: gradation, FM, Cu and Cc',
 real='<b>Why a plant keeps three stockpiles and mixes them in a fixed ratio:</b> no single stockpile has the right mix of sizes. Blending 2 parts of A, 4 parts of B and 6 parts of C gives one gradation, and its fineness modulus and shape of curve tell us whether it is well graded for concrete.',
 hint="Follow the numbers step by step: combined percent passing, then cumulative retained and FM, then the gradation curve with D10, D30 and D60.",
 aria='Table of combined percent passing for three aggregates mixed 2:4:6, a semi-log gradation curve and the values of FM, Cu and Cc',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 4(a)</div>","<u>Given:</u> aggregates A, B and C mixed in the ratio A : B : C = 2 : 4 : 6 (by mass), with the percent passing given for each. So the proportions are 2/12, 4/12 and 6/12.","<u>To find:</u> fineness modulus (FM), coefficient of curvature (C<sub>c</sub>) and coefficient of uniformity (C<sub>u</sub>) of the combined aggregate.","<u>Assumed:</u> a dash (-) in the table means that all material passes (100 % passing); sieves for FM: 38, 19, 9.5, 4.76, 2.36, 1.18, 0.6, 0.3 and 0.15 mm; nothing passes 0.3 mm, so 100 % is retained on 0.15 mm."],
["<u>Step 1: combined percent passing</u>","Combined % passing = (2A + 4B + 6C) / 12",eq("P = (2A + 4B + 6C) / 12",1),"At 19 mm: P = (2 &times; 89 + 4 &times; 55 + 6 &times; 88) / 12 = (178 + 220 + 528) / 12 = 77.17 %","At 9.5 mm: P = (2 &times; 50 + 4 &times; 15 + 6 &times; 60) / 12 = (100 + 60 + 360) / 12 = 43.33 %","The other sieves are worked in the same way (see the table in the next step)."],
["<u>Step 2: cumulative % retained</u>","Cumulative % retained = 100 &minus; % passing. Table:",TBL_BLEND],
["<u>Step 3: fineness modulus</u>","FM = &Sigma; (cumulative % retained on the standard sieves) / 100",eq("FM = (0 + 22.83 + 56.67 + 80.67 + 94.00 + 96.67 + 99.00 + 100 + 100) / 100 = 649.84 / 100",2),"<div class='box'>FM = 6.50</div>","(This is typical of a coarse aggregate.)"],
["<u>Step 4: D<sub>10</sub>, D<sub>30</sub>, D<sub>60</sub></u> (sizes at 10, 30 and 60 % passing, interpolated on the log scale of the gradation curve)","D<sub>60</sub> lies between 19 mm (77.17 %) and 9.5 mm (43.33 %):",eq("log D<sub>60</sub> = log 9.5 + (log 19 &minus; log 9.5)(60 &minus; 43.33)/(77.17 &minus; 43.33), so D<sub>60</sub> = 13.4 mm",3),"D<sub>30</sub> lies between 9.5 mm (43.33 %) and 4.76 mm (19.33 %): D<sub>30</sub> = 6.5 mm.","D<sub>10</sub> lies between 4.76 mm (19.33 %) and 2.36 mm (6.00 %): D<sub>10</sub> = 2.9 mm."],
["<u>Step 5: coefficients</u>",eq("C<sub>u</sub> = D<sub>60</sub> / D<sub>10</sub> = 13.37 / 2.91 = 4.59",4),eq("C<sub>c</sub> = D<sub>30</sub><sup>2</sup> / (D<sub>10</sub> &times; D<sub>60</sub>) = 6.47<sup>2</sup> / (2.91 &times; 13.37) = 1.08",5),"<div class='box'>FM = 6.50 &nbsp;&middot;&nbsp; C<sub>u</sub> = 4.59 &nbsp;&middot;&nbsp; C<sub>c</sub> = 1.08</div>","<u>Conclusion:</u> for a gravel-size aggregate, C<sub>u</sub> greater than 4 and C<sub>c</sub> between 1 and 3 mean a well-graded blend (C<sub>c</sub> is only just above 1)."]
];
const N=[
"Welcome. We have three aggregates, A, B and C, mixed in the ratio two to four to six by mass. That means one sixth A, one third B, and one half C. We must find the fineness modulus of the mixture, and the coefficient of curvature and the coefficient of uniformity. One assumption: the dashes in the table mean that all the material passes, so we take them as one hundred percent passing.",
"Step one, the combined percent passing. Each sieve gets the weighted average: two A plus four B plus six C, all divided by twelve. Look at the row for nineteen millimetres. Two times eighty nine, plus four times fifty five, plus six times eighty eight, divided by twelve, gives seventy seven point one seven percent. At nine point five millimetres: forty three point three three percent. Do the same for every sieve, and fill the combined column.",
"Step two, cumulative percent retained. It is just one hundred minus the percent passing. At nineteen millimetres it is twenty two point eight three. At nine point five, fifty six point six seven. At four point seven six, eighty point six seven. At two point three six, ninety four. At one point one eight, ninety six point six seven. At point six, ninety nine. At point three, one hundred, and on the pan sieve, point one five, one hundred again.",
"Step three, the fineness modulus. Add the cumulative percent retained on the standard sieves, thirty eight down to point one five, and divide by one hundred. Zero, plus twenty two point eight three, plus fifty six point six seven, plus eighty point six seven, plus ninety four, plus ninety six point six seven, plus ninety nine, plus one hundred, plus one hundred, gives six hundred forty nine point eight four. Divided by one hundred, F M equals six point five. This is a coarse aggregate blend.",
"Step four, the sizes D ten, D thirty and D sixty. Look at the gradation curve. Sieve size is on a log scale, percent passing on the vertical axis. We read the size where the curve crosses ten, thirty and sixty percent, by interpolating between the two nearest sieves on the log scale. D sixty is thirteen point four millimetres. D thirty is six point five. D ten is two point nine millimetres.",
"Step five. The coefficient of uniformity, C u, is D sixty over D ten, which is thirteen point three seven over two point nine one, equals four point five nine. The coefficient of curvature, C c, is D thirty squared over D ten times D sixty, which is one point zero eight. For gravel, C u more than four, and C c between one and three, mean well graded. So the blend is well graded, with C c just above one. The answers: F M six point five, C u four point five nine, C c one point zero eight."
];
const T=["Given and what to find","Step 1: combined % passing","Step 2: cumulative % retained","Step 3: fineness modulus","Step 4: D10, D30, D60 from the curve","Step 5: Cu and Cc"];
const GX0=70,GX1=480,GY0=300,GY1=70;''',
 draw=HELP + r'''const ph=v=>Math.max(0,Math.min(1,v)),lo=(s,x,y,col,sz)=>Tx(s,x,y,col,sz||13,true);
const SV=[50,38,25,19,9.5,4.76,2.36,1.18,.6,.3],A=[100,100,95,89,50,10,2,2,0,0],B=[100,100,100,55,15,5,2,0,0,0],C=[100,100,98,88,60,32,10,6,2,0];
const M=SV.map((s,i)=>(2*A[i]+4*B[i]+6*C[i])/12),pg=ph((t*.4)%1.5);
const row=(i,y,cols,col)=>cols.forEach((v,k)=>lo(''+v,[30,100,160,220,300,410][k],y,col,12.5));
if(st==0){lo('A : B : C = 2 : 4 : 6 by mass',24,110,ink,16);lo('proportions: 2/12, 4/12, 6/12',24,146,mute,14);lo('Find: FM, Cc and Cu of the blend',24,196,red,15);lo('Assumed: dash (-) = 100 % passing',24,246,wire,14);lo('FM sieves: 38 mm down to 0.15 mm',24,276,wire,14)}
if(st==1||st==2){const hd=st==1?['sieve','A','B','C','combined %']:['sieve','','','','passing %','cum. retained %'];row(0,70,hd,mute);
 SV.forEach((s,i)=>{const y=96+i*24,hi=(st==1&&i==3);if(hi)Bx(24,y-16,452,22,red,.12);row(i,y,st==1?[s,A[i],B[i],C[i],i/SV.length<pg?M[i].toFixed(2):'?']:[s,'','','',M[i].toFixed(2),i/SV.length<pg?(100-M[i]).toFixed(2):'?'],hi?red:ink)});
 if(st==1){lo('(2A + 4B + 6C) / 12',24,360,ink,15);lo('19 mm: (2\u00d789 + 4\u00d755 + 6\u00d788) / 12 = 77.17',24,392,red,14)}else{lo('cumulative % retained = 100 \u2212 % passing',24,360,ink,15)}}
if(st==3){const R=[0,22.83,56.67,80.67,94,96.67,99,100,100],nm=['38','19','9.5','4.76','2.36','1.18','0.6','0.3','0.15'];let sum=0;lo('cumulative % retained on:',24,80,mute,13);R.forEach((v,i)=>{const y=106+i*26;lo(nm[i]+' mm',30,y,ink,13);Bx(110,y-14,3.2*v*ph(pg*1.5-i*.08),16,wire,.6);lo(v.toFixed(2),110+3.2*v+8,y,ink,12);sum+=v});lo('sum = '+sum.toFixed(2)+'   \u2192   FM = '+(sum/100).toFixed(2),24,376,red,16);lo('FM = sum / 100',24,404,mute,13)}
if(st==4||st==5){const lx=s=>GX0+(Math.log10(50)-Math.log10(s))/Math.log10(50/.3)*(GX1-GX0),py=p=>GY0-p/100*(GY0-GY1);Ln(GX0,GY0,GX1,GY0,ink,2);Ln(GX0,GY0,GX0,GY1-10,ink,2);[50,19,9.5,4.76,2.36,.6,.3].forEach(s=>{Ln(lx(s),GY0,lx(s),GY0+5,ink,1.5);lo(''+s,lx(s)-10,GY0+20,mute,11)});[0,10,30,60,100].forEach(p=>lo(''+p,GX0-30,py(p)+4,mute,11));lo('sieve size, mm (log scale)',GX0+120,GY0+40,mute,12);lo('% passing',GX0-50,GY1-18,mute,12);
 c.strokeStyle=wire;c.lineWidth=3;c.beginPath();SV.forEach((s,i)=>{const X=lx(s),Y=py(M[i]);i?c.lineTo(X,Y):c.moveTo(X,Y)});c.stroke();SV.forEach((s,i)=>Dt(lx(s),py(M[i]),wire,4));
 [[10,2.91,'D10 = 2.9'],[30,6.47,'D30 = 6.5'],[60,13.37,'D60 = 13.4']].forEach((q,i)=>{if(i/3<pg||st==5){Ln(GX0,py(q[0]),lx(q[1]),py(q[0]),red,1.8,true);Ln(lx(q[1]),py(q[0]),lx(q[1]),GY0,red,1.8,true);Dt(lx(q[1]),py(q[0]),red,5);lo(q[2]+' mm',lx(q[1])+8,py(q[0])-6,red,12)}});
 if(st==4){lo('read the size where the curve crosses 10, 30, 60 %',24,360,ink,14);lo('(interpolate on the log scale between sieves)',24,388,mute,13)}
 if(st==5){lo('Cu = D60 / D10 = 13.37 / 2.91 = 4.59',24,376,ink,14);lo('Cc = D30\u00b2 / (D10\u00d7D60) = 1.08',24,404,ink,14);lo('Cu > 4 and 1 < Cc < 3: well graded',24,440,good,14)}}
''')
L[-1]['data'] = L[-1]['data'].replace('TBL_BLEND', json.dumps(TBL_BLEND))

# ================================================================ LESSON 8  (Oct 2024 Q4(b) + Apr 2023 Q2(b))
_pl = [['Structure', 'Linear or slightly branched chains held by weak forces', 'Cross-linked three-dimensional network of strong bonds'],
       ['Effect of heat', 'Softens on heating, hardens on cooling; can be repeated', 'Sets permanently on first heating; does not soften again, chars at high temperature'],
       ['Re-moulding / recycling', 'Can be remoulded and recycled', 'Cannot be remoulded; hard to recycle'],
       ['Hardness and strength', 'Softer, flexible, tougher', 'Harder, more rigid, more brittle'],
       ['Solvents', 'Dissolve in some solvents', 'Insoluble'],
       ['Heat and chemical resistance', 'Lower', 'Higher'],
       ['Examples', 'PVC, polyethylene, polypropylene, polystyrene, acrylic, nylon', 'Bakelite (phenol formaldehyde), urea and melamine formaldehyde, epoxy, polyester resin'],
       ['Uses', 'Pipes, sheets, tanks, damp-proof membranes, door and window sections', 'Electrical fittings, laminates, adhesives, paints and coatings']]
TBL_PLASTIC = MD.tbl(['Point', 'Thermoplastics', 'Thermosetting plastics'], _pl)
lesson(folder='plastics-building-material', tag='AMIE Oct 2024 Q4(b) / Apr 2023 Q2(b)', marks='10 marks (Oct 2024) / 8 marks (Apr 2023)', topic='Plastics, rubber, paint and glass',
 title='Plastics as a building material: properties, shortcomings, thermoplastics and thermosetting plastics (voice lesson with exam script)',
 meta='Interactive 2D lesson on plastics in construction: properties, shortcomings, and a comparison of thermoplastics with thermosetting plastics, with molecule animations. English voice teacher with the exam answer script. Based on AMIE Engineering Materials Oct 2024 Q4(b) and Apr 2023 Q2(b).',
 h1='Plastics in building: light and handy, but not perfect',
 real='<b>Why water pipes, switch plates and window sections are plastic, and why a plastic roof sheet sags in the sun:</b> plastics are light, rustproof and easy to shape, but they soften with heat and creep under load. Whether a plastic softens again after heating depends on its molecular structure.',
 hint="Watch the molecule chains in steps 1 and 4. In the heated panel on the left, the chains move and soften; on the right the cross-links hold them fixed.",
 aria='Polymer chains, density and expansion bars, and animations of thermoplastic and thermosetting molecular structure',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 4(b) (Oct 2024) and 2(b) (Apr 2023)</div>","<u>Plastics</u> are synthetic organic materials made of long-chain molecules (polymers), which can be moulded into shape by heat and pressure. They contain a resin (binder), and fillers, plasticizers, stabilizers and pigments.","<u>To write:</u> properties and shortcomings of plastics as a building material, and a comparison of thermoplastics and thermosetting plastics."],
["<u>Properties (advantages)</u>","1. Light weight: density about 900 to 2200 kg/m<sup>3</sup>, against 7850 for steel and 2400 for concrete.","2. Good strength-to-weight ratio.","3. Resistant to corrosion, rot, insects and many chemicals.","4. Good electrical and thermal insulation.","5. Easy to mould and fabricate into any shape (pipes, sheets, fittings); smooth, water-tight surface.","6. Low maintenance, available in many colours (and transparent).","7. Cheap in mass production."],
["<u>Shortcomings</u>","1. Low stiffness (low modulus of elasticity) and large deflection.","2. High thermal expansion (about 5 or more times that of steel).","3. Low heat resistance: softens at low temperature; most are combustible and give toxic fumes.","4. Creep: continuous deformation under sustained load.","5. Ageing: the sun's ultraviolet rays make it brittle and fade the colour.","6. Low surface hardness (scratches easily) and attracts dust by static charge.","7. Not biodegradable, so disposal and recycling are problems."],
["<u>Thermoplastics and thermosetting plastics</u>",TBL_PLASTIC,"<div class='box'>thermoplastic: soften again &middot; thermosetting: set once for ever</div>","<u>Conclusion:</u> plastics are chosen for non-structural uses (pipes, tanks, insulation, fittings, finishes) where their lightness and durability matter and loads and temperatures are small."]
];
const N=[
"Welcome. Plastics are made of very long molecules called polymers. Look at the picture: many small units, called monomers, join into one long chain. By heat and pressure, plastic can be moulded into shape. The question asks for the properties and shortcomings of plastics as a building material, and a comparison of thermoplastics and thermosetting plastics.",
"The properties. First, plastics are light. See the bars: steel has a density of seven thousand eight hundred fifty kilograms per cubic metre, concrete twenty four hundred, PVC about fourteen hundred, polyethylene about nine fifty. Second, plastics resist corrosion, rot, insects and many chemicals. They insulate heat and electricity, they are easily moulded into pipes, sheets and fittings, need little maintenance, come in many colours, and are cheap when mass produced.",
"Now the shortcomings. Plastics have a low stiffness, so they deflect a lot. Look at the bars: their thermal expansion is five or more times that of steel. They soften at low temperatures, most burn, and give toxic fumes. Under a constant load they creep: the curve keeps rising. Sunlight makes them brittle. They scratch easily, and are not biodegradable, so disposal is a problem. That is why plastics are used for pipes, tanks, insulation and finishes, not for main structure.",
"Now compare the two families. On the left, a thermoplastic: long separate chains held by weak forces. Watch the heat: when heated, the chains slide and the plastic softens. When cooled, it hardens again, and you can repeat this, which is why it can be remoulded and recycled. On the right, a thermosetting plastic: the chains are joined by strong cross links, a three dimensional network. Heated once, it sets for ever. It does not soften again, and strong heat only chars it.",
"To finish, the table. Structure: linear chains against cross linked network. Heat: soften again against set once. Remoulding: yes against no. Hardness: softer and tougher against harder and more brittle. Examples of thermoplastics: PVC, polyethylene, polystyrene, acrylic. Thermosetting: bakelite, urea and melamine formaldehyde, epoxy. Remember the one line: thermoplastics soften again, thermosets set once for ever."
];
const T=["Welcome: what is a plastic","Properties","Shortcomings","Thermoplastic vs thermosetting: structure","Comparison summary"];
const GX0=70,GX1=480;''',
 draw=HELP + r'''const ph=v=>Math.max(0,Math.min(1,v)),lo=(s,x,y,col,sz)=>Tx(s,x,y,col,sz||13,true);
const pg=ph((t*.35)%1.4),CA='#c0392b',CB='#2f6fd0';
const bar=(l,v,max,y,col,unit)=>{lo(l,24,y+13,ink,12.5);Bx(150,y,300*v/max*pg,18,col,.75);lo(v+unit,156+300*v/max*pg,y+14,ink,12)};
if(st==0){for(let k=0;k<2;k++){for(let i=0;i<12;i++){const x=60+i*34,y=110+k*70+Math.sin(t*2+i*.6+k)*6;if(i)Ln(x-34,110+k*70+Math.sin(t*2+(i-1)*.6+k)*6,x,y,wire,3);Dt(x,y,k?CB:CA,8)}}lo('monomer units joined into a long chain = polymer',60,92,ink,13);
 lo('Plastic = polymer + fillers, plasticizer,',24,310,ink,14);lo('stabilizer, pigment',24,334,ink,14);lo('moulded by heat and pressure',24,364,mute,13);lo('Asked: properties, shortcomings, thermoplastic vs thermosetting',24,410,wire,12.5)}
if(st==1){lo('density, kg/m\u00b3 (typical)',24,80,mute,12);bar('steel',7850,7850,92,'#6b7280','');bar('concrete',2400,7850,122,'#9aa0a6','');bar('PVC',1400,7850,152,CB,'');bar('polyethylene',950,7850,182,CB,'');
 ['light weight, high strength-to-weight','resist corrosion, rot, insects, chemicals','electrical and thermal insulation','easily moulded, water-tight, smooth','low maintenance, many colours','cheap in mass production'].forEach((s,i)=>lo((i+1)+'. '+s,24,260+i*26,ink,12.5))}
if(st==2){lo('thermal expansion, \u00d710\u207b\u2076 per \u00b0C (typical)',24,80,mute,12);bar('steel',12,70,92,'#6b7280','');bar('concrete',10,70,120,'#9aa0a6','');bar('PVC (about)',60,70,148,CA,'');
 lo('creep: strain grows under constant load',24,210,mute,12);Ln(GX0,300,GX1,300,ink,2);Ln(GX0,300,GX0,225,ink,2);c.strokeStyle=CA;c.lineWidth=3;c.beginPath();for(let i=0;i<=60*pg;i++){const x=i/60,X=GX0+x*(GX1-GX0),Y=300-(1-Math.exp(-3*x))*50-x*20;i?c.lineTo(X,Y):c.moveTo(X,Y)}c.stroke();lo('time \u2192',GX1-60,318,mute,11);
 ['low stiffness, large deflection','low heat resistance, burn, toxic fumes','UV ageing: brittle, colour fades','scratch easily, attract dust','not biodegradable'].forEach((s,i)=>lo((i+1)+'. '+s,24,350+i*24,ink,12.5))}
if(st==3){const h=.5+.5*Math.sin(t*1.4);lo('THERMOPLASTIC',50,80,CB,14);lo('THERMOSETTING',310,80,CA,14);
 for(let i=0;i<5;i++){c.strokeStyle=CB;c.lineWidth=3;c.beginPath();for(let x=50;x<=240;x+=4){const y=120+i*32+Math.sin(x/12+t*3*h+i)*(2+10*h);x==50?c.moveTo(x,y):c.lineTo(x,y)}c.stroke()}
 for(let i=0;i<5;i++){c.strokeStyle=CA;c.lineWidth=3;c.beginPath();for(let x=290;x<=480;x+=4){const y=120+i*32+Math.sin(x/12+i)*3;x==290?c.moveTo(x,y):c.lineTo(x,y)}c.stroke()}
 for(let i=0;i<4;i++)for(let k=0;k<4;k++){const x=315+k*50;Ln(x,120+i*32+Math.sin(x/12+i)*3,x,120+(i+1)*32+Math.sin(x/12+i+1)*3,ink,3)}
 lo('heat',24,290,red,13);Bx(70,277,160*h,14,red,.6);lo(h>.6?'chains slide: softens':'cooled: hardens again',50,320,CB,13);lo('cross-linked: stays solid',300,320,CA,13);
 lo('long separate chains, weak forces',24,364,ink,13);lo('3-D network of strong cross-links',24,388,ink,13);lo('can be remoulded and recycled / sets once for ever',24,420,wire,13)}
if(st==4){lo('Thermoplastics',40,90,CB,16);lo('Thermosetting plastics',280,90,CA,16);[['linear chains','cross-linked network'],['soften again on heating','set once, never soften'],['can be remoulded','cannot be remoulded'],['softer, tougher','harder, more brittle'],['PVC, polyethylene, acrylic','bakelite, melamine, epoxy']].forEach((r,i)=>{lo(r[0],40,130+i*52,ink,13);lo(r[1],280,130+i*52,ink,13)});lo('thermoplastics soften again; thermosets set once for ever',24,420,good,14)}
''')
L[-1]['data'] = L[-1]['data'].replace('TBL_PLASTIC', json.dumps(TBL_PLASTIC))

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
    add_ui.patch(k['folder'], PTR_EM[k['folder']], SUBJ)

for k in L:
    build(k)
print(len(L), 'materials lessons built')
