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
