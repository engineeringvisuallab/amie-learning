# BFM Apr 2024, batch 1 (Q1-Q4). Reuses the helpers of the Oct 2024 builder. Run from repo root.
import re,glob
b1=open('tools/build_bfm2024_b1.py',encoding='utf-8').read()
exec(b1[:b1.index("add('bf24-flow-definitions'")])
raw_q=open('assets/questions_bfm.js',encoding='utf-8').read()
Q=json.JSONDecoder().raw_decode(raw_q[raw_q.index('AMIEQ.bfm=')+10:])[0]['apr2024']
QDATA={k:[Q[k][0],'@CARD'] for k in Q}
def box(s): return "<div class='box'>"+s+" &nbsp; (Ans.)</div>"

# rheological diagram drawn inside the answer script
RH=("<svg viewBox='0 0 330 220' style='width:100%;max-width:360px;background:#fff'><g fill='none' stroke='#111' stroke-width='2'><path d='M40 10V190H310'/>"
 "<path d='M40 190L260 60' stroke='#1565c0'/><path d='M40 190C70 110 160 70 280 50' stroke='#2e7d32'/><path d='M40 190C160 180 220 130 250 30' stroke='#c62828'/><path d='M40 120L250 20' stroke='#6a1b9a'/></g>"
 "<g font-size='11' fill='#111'><text x='6' y='20'>&tau;</text><text x='285' y='208'>du/dy</text><text x='262' y='66'>Newtonian</text><text x='255' y='46'>Pseudoplastic</text><text x='232' y='24'>Dilatant</text><text x='120' y='60'>Bingham plastic</text><text x='44' y='20'>Ideal solid (on this axis)</text><text x='120' y='204'>Ideal fluid (on this axis)</text></g></svg>")

add('bfa24-rheology','Q1(a)','Q1(b)','Rheological diagrams of different materials',
 'Each curve shows how shear stress grows with rate of deformation.','Paint, toothpaste and concrete are designed using these curves.',
 [('Diagram','Draw shear stress against velocity gradient.',[("<u>Rheology:</u> study of flow and deformation. The diagram plots shear stress τ against du/dy.",""),(RH,"")]),
  ('Newtonian','Start with ideal and Newtonian fluids.',[("<b>Ideal fluid:</b> τ = 0 for any du/dy (horizontal axis). No real example.",""),("<b>Newtonian:</b> τ = μ du/dy, straight line through origin, constant μ. Examples: water, air, petrol.","")]),
  ('Non-Newtonian','Now the curved ones.',[("<b>Pseudoplastic (shear thinning):</b> τ = K(du/dy)<sup>n</sup>, n &lt; 1; apparent viscosity falls. Examples: paint, blood, polymer solutions.",""),("<b>Dilatant (shear thickening):</b> n &gt; 1; viscosity rises. Examples: starch in water, wet sand.","")]),
  ('Plastic','Finally plastics and solids.',[("<b>Bingham plastic:</b> τ = τ<sub>0</sub> + μ<sub>p</sub> du/dy; flows only after yield stress τ<sub>0</sub>. Examples: toothpaste, sewage sludge, drilling mud.",""),("<b>Ideal solid:</b> no continuous deformation (vertical axis). A real elastic solid such as steel is close to it.","")])],
 "win(0,10,0,10);frame();plot(x=>0.7*x,wire,3,false,0,10);plot(x=>2.8*Math.sqrt(x),good,3,false,0,10);plot(x=>0.09*x*x,red,3,false,0,10);plot(x=>3+0.7*x,mute,3,false,0,10);const x=(k*3)%10;pt(x,0.7*x,wire,false,'');pt(x,2.8*Math.sqrt(x),good,false,'');pt(x,0.09*x*x,red,false,'');tx('orange Newtonian, green thinning, red thickening, grey Bingham',14,28,ink,12);")
add('bfa24-rotating-shaft','Q1(b)','Q1(b)','Shaft in an oil-filled bearing: speed and power lost',
 'The thin oil film resists the rotation.','Every journal bearing loses some power like this.',
 [('Data','Write the data and the film thickness.',[("<u>Given:</u> d = 72 mm, D = 74 mm, L = 0.8 m, μ = 2.5 poise = 0.25 Pa·s, T = 1.4 N·m",""),("h = ${f('74 − 72','2')} = 1 mm, r = 0.036 m","Film is thin, so the velocity profile is linear.")]),
  ('Torque','Torque is shear force times radius.',[("τ = μ ${f('ωr','h')}, &nbsp; T = τ (2πrL) r = ${f('2πμωr³L','h')}","")]),
  ('Speed','Solve for the angular speed.',[("1.4 = ${f('2π × 0.25 × ω × 0.036³ × 0.8','0.001')} = 0.05863 ω",""),("ω = 23.88 rad/s",""),(box("N = ${f('60ω','2π')} = 228 rpm"),"")]),
  ('Power','Find the power lost.',[(box("P = Tω = 1.4 × 23.88 = 33.4 W"),"")])],
 "win(-4,4,-4,4);frame();const C=(r,col,w)=>{for(let i=0;i<60;i++){const a=i*Math.PI/30,b=a+Math.PI/30;ln2(r*Math.cos(a),r*Math.sin(a),r*Math.cos(b),r*Math.sin(b),col,w)}};C(3,wire,8);C(2.4,good,4);const a=k*3;ln2(0,0,2.4*Math.cos(a),2.4*Math.sin(a),red,3);tx('oil film between shaft and bearing',14,28,ink,14);")
add('bfa24-manometer-liquid-b','Q1(c)','Q2(b)','Specific gravity of liquid B from a two-stage manometer',
 'Go from A to the open end one liquid at a time.','Such manometers measure small suction pressures.',
 [('Start','Convert the gauge pressure to head of water.',[("p<sub>A</sub> = −0.15 kg/cm² ⇒ h<sub>A</sub> = −1.5 m of water","1 kg/cm² = 10 m of water.")]),
  ('Liquid A','Go down through liquid A.',[("h<sub>C</sub> = −1.5 + 1.6 (9.50 − 9.00) = −0.70 m","Going down adds pressure."),("h<sub>D</sub> = h<sub>C</sub>","Same level, same liquid.")]),
  ('Air','Air has negligible weight.',[("h<sub>E</sub> = h<sub>D</sub> = −0.70 m of water","")]),
  ('Liquid B','Balance liquid B with the open limb.',[("h<sub>G</sub> = 0 (open), h<sub>F</sub> = h<sub>G</sub>",""),("−0.70 + s<sub>B</sub> (10.25 − 9.60) = 0",""),(box("s<sub>B</sub> = ${f('0.70','0.65')} = 1.08"),"")])],
 "win(0,10,8,11);frame();ln2(2,9.5,3,9.5,wire,6);ln2(3,9.5,3,9,wire,10);ln2(3,9,4,9,wire,10);ln2(4,9,4,10.25,mute,2,true);ln2(4,10.6,6,10.6,mute,2,true);ln2(6,10.25,6,9.4,good,10);ln2(6,9.4,8,9.4,good,10);ln2(8,9.4,8,9.6,good,10);pt(2,9.5,ink,false,'A');pt(4,9,ink,false,'D');pt(6,10.25,ink,false,'E');pt(8,9.6,ink,false,'G');const i=Math.floor(k*1.5)%4;pt([2,4,6,8][i],[9.5,9,10.25,9.6][i],red,false,'');")
add('bfa24-continuity','Q2(a)','Q1(b)','General continuity equation in Cartesian coordinates',
 'Mass entering minus mass leaving equals mass stored.','Every flow simulation solves this equation.',
 [('Element','Take a small fixed box.',[("Take a fixed element dx dy dz with velocity components u, v, w and density ρ.","Mass is neither created nor destroyed.")]),
  ('Flux','Find the net mass leaving along x.',[("Mass in through left face = ρu dy dz",""),("Mass out through right face = [ρu + ${f('∂(ρu)','∂x')} dx] dy dz",""),("Net outflow in x = ${f('∂(ρu)','∂x')} dx dy dz","Similarly for y and z.")]),
  ('General','Equate to the rate of decrease of mass inside.',[("Rate of increase of mass = ${f('∂ρ','∂t')} dx dy dz",""),(box("${f('∂ρ','∂t')} + ${f('∂(ρu)','∂x')} + ${f('∂(ρv)','∂y')} + ${f('∂(ρw)','∂z')} = 0"),"General form: any fluid, steady or unsteady.")]),
  ('Reduce','Now the two special cases.',[("(i) Steady flow (∂ρ/∂t = 0): ${f('∂(ρu)','∂x')} + ${f('∂(ρv)','∂y')} + ${f('∂(ρw)','∂z')} = 0",""),("(ii) Incompressible 2D flow (ρ constant, w = 0): ${f('∂u','∂x')} + ${f('∂v','∂y')} = 0","")])],
 "win(-4,4,-4,4);frame();ln2(-1.5,-1.5,1.5,-1.5,wire,3);ln2(1.5,-1.5,1.5,1.5,wire,3);ln2(1.5,1.5,-1.5,1.5,wire,3);ln2(-1.5,1.5,-1.5,-1.5,wire,3);for(let i=0;i<4;i++){const s=(k*2+i*2)%8-4;pt(s,-0.5+i*0.3,good,false,'');pt(-0.5+i*0.3,s,red,false,'')}tx('in = out + stored',14,28,ink,14);")
add('bfa24-gate-force','Q3(a)','Q4(a)','Force to hold a hinged 4 m wide gate',
 'Take moments about the hinge.','Flood gates are held by struts and hydraulic jacks like this.',
 [('Geometry','Read the geometry of the hinge.',[("<u>Given:</u> width 4 m, H = 8 m, arm = 5 m, horizontal offset = 3 m",""),("Hinge is √(5² − 3²) = 4 m below the bottom of the gate",""),("<u>Assumed:</u> gate and arm form one rigid body; P is perpendicular to the 5 m arm; self weight neglected.","")]),
  ('Force','Find the water force.',[("F = γh̄A = 9.81 × 4 × (8 × 4) = 1255.7 kN",""),("It acts H/3 = 2.667 m above the bottom of the gate","")]),
  ('Moment','Balance moments about the hinge.',[("Height of F above hinge = 4 + 2.667 = 6.667 m",""),("P × 5 = 1255.7 × 6.667","")]),
  ('Result','Solve for P.',[(box("P = 1674 kN"),"")])],
 "win(-6,7,-1,13);frame();ln2(-6,0,7,0,ink,3);ln2(0,4,0,12,wire,9);ln2(-3,0,0,4,wire,5);for(let y=5;y<=11;y+=1.5){const L=(12-y)/2+0.3*Math.sin(k*3);ln2(L+0.3,y,0.3,y,good,3)}ln2(0,4,2.4,2.2,red,4);pt(-3,0,ink,false,'Hinge');pt(2.4,2.2,red,false,'P');pt(0,6.67,good,false,'F');")
add('bfa24-rotating-cylinder','Q3(b)','Q3(b)','Pressures in a spinning cylinder with a vented lid',
 'At 12 rad/s the air reaches the bottom.','Centrifugal pumps and separators work with this pressure rise.',
 [('Data','Write the data.',[("<u>Given:</u> R = 0.6 m, water 0.6 m, air 0.2 m, ω = 12 rad/s",""),("<u>Assumed:</u> central opening is open to air; no water spills. Gauge pressures.",""),("Surface: z = z<sub>0</sub> + ${f('ω²r²','2g')} = z<sub>0</sub> + 7.339 r²","z measured from the base.")]),
  ('Check','First check where the vertex lies.',[("If the surface only touched the lid: air volume = ${f('πr₁²h','2')} = π × 0.6² × 0.2",""),("h = 1.03 m &gt; 0.8 m ⇒ vertex is below the base: centre of base is dry","")]),
  ('Vertex','Use the air volume to find the vertex.',[("Let z<sub>0</sub> = −a. Air volume = ${f('π','7.339')} ∫<sub>0</sub><sup>0.8</sup> (z + a) dz = 0.072π",""),("0.32 + 0.8a = 0.5284 ⇒ a = 0.2605 m","")]),
  ('Pressures','Find the three pressures.',[("Centre of bottom is in air:",""),(box("p<sub>centre</sub> = 0"),""),("At A (r = 0.6, z = 0): head = 7.339 × 0.36 − 0.2605 = 2.382 m",""),(box("p<sub>A</sub> = 9.81 × 2.382 = 23.36 kPa"),""),("At B (z = 0.8): head = 2.382 − 0.8 = 1.582 m",""),(box("p<sub>B</sub> = 15.52 kPa"),"")])],
 "win(-0.8,0.8,-0.4,1.2);frame();ln2(-0.6,0,0.6,0,wire,5);ln2(-0.6,0,-0.6,0.8,wire,5);ln2(0.6,0,0.6,0.8,wire,5);ln2(-0.6,0.8,-0.1,0.8,wire,5);ln2(0.1,0.8,0.6,0.8,wire,5);const w=6+6*Math.sin(k*0.7)**2,K=w*w/19.62;let r1=Math.pow(0.144/K/K,0.25),a;if(K*r1*r1<=0.8){const z0=0.8-K*r1*r1;plot(x=>z0+K*x*x,good,3,false,-r1,r1)}else{a=(0.072*K-0.32)/0.8;const lo=Math.sqrt(a/K),hi=Math.sqrt((0.8+a)/K);plot(x=>K*x*x-a,good,3,false,lo,hi);plot(x=>K*x*x-a,good,3,false,-hi,-lo)}pt(-0.6,0,red,false,'A');pt(-0.6,0.8,red,false,'B');tx('omega = '+w.toFixed(1)+' rad/s',14,28,ink,14);")
add('bfa24-reynolds-transport','Q4(a)','Q1(b)','Reynolds transport theorem',
 'Follow the system as it moves out of the control volume.','It turns the laws of particles into laws for pipes, pumps and jets.',
 [('Terms','Define system, control volume and property.',[("B = any extensive property of the system, b = ${f('dB','dm')} its value per unit mass.",""),("System: fixed mass. Control volume (CV): fixed region; control surface (CS) bounds it.","At time t the system fills the CV.")]),
  ('Change','Compare the system at two instants.',[("At t: B<sub>sys</sub> = B<sub>CV</sub>(t)",""),("At t + Δt: B<sub>sys</sub> = B<sub>CV</sub>(t+Δt) − ΔB<sub>in</sub> + ΔB<sub>out</sub>","Part I has entered, part III has left.")]),
  ('Limit','Divide by delta t and take the limit.',[("${f('dB<sub>sys</sub>','dt')} = ${f('∂B<sub>CV</sub>','∂t')} + Ḃ<sub>out</sub> − Ḃ<sub>in</sub>","")]),
  ('Theorem','Write the integral form.',[("Flux through dA = ρb (V·n) dA, positive outward",""),(box("${f('dB<sub>sys</sub>','dt')} = ${f('∂','∂t')} ∫<sub>CV</sub> ρb dV + ∮<sub>CS</sub> ρb (V·n) dA"),"")]),
  ('Meaning','Explain each term.',[("Left side: rate of change of B of the moving system.",""),("First term: rate of storage of B inside the CV (zero in steady flow).",""),("Second term: net rate of outflow of B across the CS.",""),("B = mass (b = 1) gives continuity; momentum (b = V) gives the momentum equation; energy (b = e) gives the energy equation.","")])],
 "win(0,10,0,10);frame();const box2=(x,col,w)=>{ln2(x,3,x+4,3,col,w);ln2(x+4,3,x+4,7,col,w);ln2(x+4,7,x,7,col,w);ln2(x,7,x,3,col,w)};box2(2,wire,5);box2(2+1.8*((k)%1),red,3);tx('orange: control volume, red: system',14,28,ink,14);")
add('bfa24-tee-force','Q4(b)','Q4(b)','Force on a Tee that splits water into two free jets',
 'Momentum leaves in two directions.','Pipe supports are designed for these forces.',
 [('Velocity','Use continuity for the inlet velocity.',[("Q = 9 × 0.2 + 9 × 0.4 = 1.8 + 3.6 = 5.4 m³/s",""),("V<sub>1</sub> = ${f('5.4','0.9')} = 6 m/s","")]),
  ('Pressure','Use Bernoulli to a free jet.',[("p<sub>1</sub> = ${f('ρ (V² − V<sub>1</sub>²)','2')} = 500 × (81 − 36) = 22 500 Pa (gauge)","Jets are at atmospheric pressure.")]),
  ('X','Momentum in the x direction.',[("R<sub>x</sub> + p<sub>1</sub>A<sub>1</sub> = ρ (3.6 × 9 − 5.4 × 6) = 0",""),(box("R<sub>x</sub> = −20.25 kN (towards left)"),"R is the force of the pipe on the Tee.")]),
  ('Y','Momentum in the y direction.',[(box("R<sub>y</sub> = 1000 × 1.8 × 9 = +16.2 kN (upward)"),"")])],
 "win(-4,4,-4,4);frame();ln2(-4,0,1,0,wire,16);ln2(1,0,1,2,wire,8);const s=(k*3)%4;pt(-4+s,0,good,false,'');pt(1+s*0.7,0,good,false,'');pt(1,2+s*0.5,good,false,'');ln2(-1,-1.5,-3,-1.5,red,4);ln2(-1,-1.5,-1,0,red,4);tx('red: force of pipe on Tee',14,28,ink,14);")

tail=src[src.index("def q(s): return"):]
for a,b in [("['math1']","['bfm']"),('head = (\'<div class="tag">Mathematics-I','head = (\'<div class="tag">Basic Fluid Mechanics'),("Mathematics-I April","Basic Fluid Mechanics April"),("AMIE Apr 2023","AMIE Apr 2024"),("April 2023","April 2024"),("[['apr2023', d['q']","[['apr2024', d['q']"),("'lessons/math1/' + d","'lessons/bfm/' + d"),("'lessons/math1/%s/lesson.html' % d","'lessons/bfm/%s/lesson.html' % d")]:
    tail=tail.replace(a,b)
exec(tail)

# printed question card (with figure) and Fluid back link
for d in L:
    p='lessons/bfm/%s/lesson.html'%d['folder']; t=open(p,encoding='utf-8',newline='').read()
    i=t.index('<!--examq-->');j=t.index('<!--/examq-->')
    card='<!--examq--><div class="card exq" style="margin:12px 0"><span class="tag">Question - AMIE Apr 2024 Q. No. %s(%s) - %d marks</span>%s</div>'%(d['q'][1],d['q'][3],Q[d['q']][0],Q[d['q']][1])
    t=t[:i]+card+t[j:]
    t=t.replace('subjects/math1/index.html"','subjects/bfm/index.html"').replace('&larr; Mathematics-I lessons','&larr; Basic Fluid Mechanics lessons')
    open(p,'w',encoding='utf-8',newline='').write(t)

# Q2(b) is the same pump question as Oct 2025 Q2(a): tag it and show its card there
raw=open('assets/catalog.js',encoding='utf-8').read(); i=raw.index('window.AMIE = ')+14
C,n=json.JSONDecoder().raw_decode(raw[i:])
l=next(l for l in C['bfm']['lessons'] if l['folder']=='pump-jet-power')
if ['apr2024','Q2(b)',12] not in l['qs']: l['qs'].append(['apr2024','Q2(b)',12])
open('assets/catalog.js','w',encoding='utf-8',newline='').write(raw[:i]+json.dumps(C)+raw[i+n:])
p='lessons/bfm/pump-jet-power/lesson.html'; t=open(p,encoding='utf-8',newline='').read()
if 'AMIE Apr 2024 Q. No. 2(b)' not in t:
    card='<div class="card exq" style="margin:12px 0"><span class="tag">Also asked - AMIE Apr 2024 Q. No. 2(b) - 12 marks</span>%s</div>'%Q['Q2(b)'][1]
    assert '<!--/examq-->' in t
    open(p,'w',encoding='utf-8',newline='').write(t.replace('<!--/examq-->','<!--/examq-->\n'+card,1))
