# BFM Oct 2024, batch 1. Reuses the math1 builder, pointed at bfm. Run from repo root.
import json
src=open('tools/build_apr2023_b2.py',encoding='utf-8').read()
exec(src[:src.index("lesson(folder=")])
raw=open('assets/catalog.js',encoding='utf-8').read(); i=raw.index('window.AMIE = ')+14
C,n=json.JSONDecoder().raw_decode(raw[i:]); B=C['bfm']
if not any(p['id']=='2024' for p in B['papers']):
    B['papers'].append({'id':'2024','short':'Oct 2024','label':'Oct 2024 paper','info':'Section A (Old & New) · October 2024 exam · dated 12/03/2025'})
def old(q): return next(l for l in B['lessons'] if ['2026',q] in [x[:2] for x in l['qs']])
for mine,same,m in [('Q1(a)','Q1(a)',6),('Q4(a)','Q3(a)',10)]:
    l=old(same)
    if ['2024',mine,m] not in l['qs']: l['qs'].append(['2024',mine,m])
open('assets/catalog.js','w',encoding='utf-8',newline='').write(raw[:i]+json.dumps(C)+raw[i+n:])
QDATA={
'Q1(b)':[6,'Define and explain the following:<br>(i) Ideal fluid, (ii) Steady flow, (iii) Uniform flow, (iv) Stream line, (v) Critical flow.'],
'Q3(b)':[10,'Determine the horizontal and vertical components of force acting on the radial gate shown in Fig. for Q. No. 3(b) and their line of action. Also determine the moment about an axis normal to the paper through point O.<br>(Figure data: r = 2 m, gate 2 m wide, water surface 3 m above A.)'],
'Q4(b)':[10,'A 90° V-notch is used for measuring a discharge of 34 l/s. An error of 2 mm was made while measuring the head over the notch. Calculate the percentage error in discharge. Consider that C<sub>d</sub> = 0.6.'],
'Q5(b)':[10,'Water is flowing from a large reservoir through a 150 mm diameter and 160 m long commercial steel pipe and discharges into the atmosphere as shown in Fig. for Q. No. 5(b). Find the head loss and flow rate of water through the pipe. The kinematic viscosity of water is 1.15×10<sup>−6</sup> m²/s.<br>(Figure data: head 30 m, entrance K = 0.5, valve K = 2.)'],
'Q6(c)':[10,'Water is flowing at the rate of 0.3 m³/s through a reducer bend as shown in Fig. for Q. No. 6(c). The inlet diameter is 280 mm and the outlet diameter is 140 mm. The center of the outlet section is 1.6 m below the center of the outlet section. If the inlet pressure is 160 kPa, find the force exerted by water on the bend.'],
'Q7(b)':[10,'Air at 690 kPa absolute and 38°C in a large tank enters a converging-diverging nozzle. The exit flow from the nozzle discharges into the atmosphere. The nozzle exit diameter is 50 mm. Calculate the maximum mass flow rate and throat diameter.']}
def add(folder,q,like,title,hint,real,steps,draw,**kw):
    lesson(folder=folder,q=q,topic=old(like)['topic'],title=title,also=[],hint=hint,real=real,
      steps=[(a,v,l,'g2(0,0)',a) for a,v,l in steps],draw="const k=performance.now()/1500;"+draw,**kw)

add('bf24-flow-definitions','Q1(b)','Q1(b)','Ideal fluid, steady, uniform, streamline and critical flow',
 'The arrows follow the streamlines.','Engineers name the type of flow before choosing a formula.',
 [('Ideal fluid','Define an ideal fluid.',[("(i) Ideal fluid: a fluid with no viscosity that is incompressible.","No shear stress acts, and surface tension is neglected. No real fluid is ideal.")]),
  ('Steady','Define steady flow.',[("(ii) Steady flow: at a point, velocity, pressure and density do not change with time.","∂V/∂t = 0. Example: constant discharge through a pipe.")]),
  ('Uniform','Define uniform flow.',[("(iii) Uniform flow: at an instant, velocity is the same at every section along the flow.","∂V/∂s = 0. Example: a long pipe of constant diameter.")]),
  ('Streamline','Define a stream line.',[("(iv) Stream line: a line whose tangent at each point gives the velocity direction.","dx/u = dy/v = dz/w. No flow crosses it.")]),
  ('Critical','Define critical flow.',[("(v) Critical flow: open channel flow with Froude number V/√(gD) = 1.","Specific energy is minimum for the given discharge. D is the hydraulic depth.")])],
 "win(-4,4,-4,4);frame();for(const y of [-2,0,2]){const F=x=>y*(1+0.25*Math.exp(-x*x));plot(F,wire,3,false,-4,4);const x=(k*2+y)%8-4;pt(x,F(x),red,false,'')}")
add('bf24-radial-gate','Q3(b)','Q4(a)','Forces on a quarter-circle radial gate',
 'Every pressure force on the arc points through O.','Spillway gates use this shape so water pressure gives no torque at the pivot.',
 [('Horizontal','Force on the vertical projection.',[("F<sub>H</sub> = γh̄A = 9.81 × 4 × (2 × 2) = 156.96 kN (towards O side)","The projection lies 3 m to 5 m below the surface."),("h<sub>p</sub> = h̄ + ${f('I<sub>G</sub>','Ah̄')} = 4 + ${f('1.333','4 × 4')} = 4.083 m below the surface","I = 2 × 2³/12.")]),
  ('Vertical','Weight of imaginary water above the arc.',[("Area = 2 × 3 + ${f('π × 2²','4')} = 9.142 m²","Rectangle plus quarter circle."),("F<sub>V</sub> = 9.81 × 9.142 × 2 = 179.36 kN (upward)","")]),
  ('Line','Locate the vertical force.',[("x̄ = ${f('6 × 1 + 3.142 × 0.849','9.142')} = 0.948 m left of O","Quarter circle centroid 4r/3π = 0.849 m.")]),
  ('Moment','Take moments about O.',[("M<sub>O</sub> = 156.96 × 1.083 − 179.36 × 0.948 ≈ 0","h_p − 3 = 1.083 m below O."),("<div class='box'>F<sub>H</sub> = 156.96 kN, F<sub>V</sub> = 179.36 kN, M<sub>O</sub> = 0 &nbsp; (Ans.)</div>","The resultant passes through O.")])],
 "win(-4,1,-2.5,3.5);frame();ln2(-4,3,-2,3,good,2);ln2(-2,0,-2,3,wire,4);for(let i=0;i<30;i++){const a=Math.PI+i*Math.PI/60,b=a+Math.PI/60;ln2(2*Math.cos(a),2*Math.sin(a),2*Math.cos(b),2*Math.sin(b),wire,4)}const a=Math.PI*(1.25+0.2*Math.sin(k));ln2(2*Math.cos(a),2*Math.sin(a),0,0,red,3,true);pt(0,0,ink,false,'O');pt(-2,0,ink,false,'A');pt(0,-2,ink,false,'C');")
add('bf24-vnotch-error','Q4(b)','Q6(b)','Percentage error in V-notch discharge',
 'A small error in head is magnified 2.5 times.','Irrigation flow meters must read the head accurately.',
 [('Head','Find the head for 34 litres per second.',[("Q = ${f('8','15')} C<sub>d</sub> √(2g) tan(θ/2) H<sup>5/2</sup>","θ = 90°."),("0.034 = 1.417 H<sup>5/2</sup> ⇒ H = 0.225 m = 224.9 mm","")]),
  ('Differentiate','Relate the errors.',[("${f('dQ','Q')} = ${f('5','2')} ${f('dH','H')}","Take logarithm and differentiate.")]),
  ('Result','Substitute.',[("<div class='box'>${f('dQ','Q')} = 2.5 × ${f('2','224.9')} = 2.22 % &nbsp; (Ans.)</div>","")])],
 "win(0,0.3,0,0.075);frame();const F=h=>1.417*h**2.5;plot(F,wire,4,false,0,0.3);pt(0.225,0.034,red,false,'34 l/s');")
add('bf24-reservoir-pipe','Q5(b)','Q5(b)','Head loss and flow from a reservoir through a steel pipe',
 'The 30 m head is shared by losses and exit velocity.','Water supply mains are sized with this calculation.',
 [('Energy','Write energy equation from surface to outlet.',[("30 = ${f('V²','2g')} (1 + 0.5 + 2 + f ${f('L','D')}), ${f('L','D')} = 1066.7","Exit velocity head, entrance, valve and friction.")]),
  ('Friction','Iterate with the Moody diagram.',[("${f('ε','D')} = ${f('0.046','150')} = 0.00031; try f = 0.016","Commercial steel."),("V = √(${f('30 × 19.62','20.57')}) = 5.35 m/s","")]),
  ('Check','Check the Reynolds number.',[("Re = ${f('5.35 × 0.15','1.15 × 10<sup>−6</sup>')} = 6.98 × 10<sup>5</sup> ⇒ f = 0.016","Agrees.")]),
  ('Results','Find head loss and discharge.',[("h<sub>L</sub> = 30 − ${f('V²','2g')} = 28.54 m",""),("<div class='box'>h<sub>L</sub> = 28.54 m, Q = 0.0945 m³/s &nbsp; (Ans.)</div>","Q = AV.")])],
 "win(0,10,-2,34);frame();ln2(0,30,3,30,good,3);ln2(3,0,3,30,wire,4);ln2(3,0,10,0,wire,5);ln2(3,29.5,10,1.46,red,2,true);pt(3+(k*3)%7,0,good,false,'');tx('energy line (red)',14,28,ink,14);")
add('bf24-reducer-bend','Q6(c)','Q4(b)','Force of water on a reducer bend',
 'The water is turned through 120°.','Thrust blocks at pipe bends are designed for this force.',
 [('Velocities','Find the velocities.',[("V<sub>1</sub> = ${f('0.3','0.06158')} = 4.87 m/s, V<sub>2</sub> = ${f('0.3','0.01539')} = 19.49 m/s","")]),
  ('Pressure','Use Bernoulli with no loss.',[("p<sub>2</sub> = 160 + 9.81 × 1.6 + ${f('4.87² − 19.49²','2')} = −2.3 kPa gage","Outlet is 1.6 m below inlet.")]),
  ('X','Momentum along the inlet.',[("R<sub>x</sub> + p<sub>1</sub>A<sub>1</sub> + p<sub>2</sub>A<sub>2</sub> cos 60° = ρQ(−V<sub>2</sub> cos 60° − V<sub>1</sub>)","p₁A₁ = 9852 N."),("R<sub>x</sub> = −14.22 kN","")]),
  ('Y','Momentum normal to the inlet.',[("R<sub>y</sub> + p<sub>2</sub>A<sub>2</sub> sin 60° = −ρQV<sub>2</sub> sin 60° ⇒ R<sub>y</sub> = −5.03 kN","Weight of water in the bend is neglected (volume not given).")]),
  ('Result','Force on the bend is opposite.',[("<div class='box'>F = √(14.22² + 5.03²) = 15.08 kN at 19.5° above the inlet direction &nbsp; (Ans.)</div>","")])],
 "win(-4,4,-4,4);frame();ln2(-3,2,1,2,wire,10);ln2(1,2,-1,-1.46,wire,6);ln2(1,2,3.84,3.0,red,4);pt(3.84,3.0,red,false,'F');pt(-3+(k*2)%4,2,good,false,'');",
 note='The paper prints "below the center of the outlet section". It should be the inlet section.')
add('bf24-cd-nozzle','Q7(b)','Q7(b)','Maximum mass flow and throat of a nozzle',
 'Flow is sonic at the throat.','Rocket and steam nozzles are sized this way.',
 [('Mach','Exit Mach number for full expansion.',[("${f('p<sub>0</sub>','p<sub>e</sub>')} = ${f('690','101.325')} = (1 + 0.2M²)<sup>3.5</sup> ⇒ M<sub>e</sub> = 1.91","Full expansion to atmosphere is assumed.")]),
  ('Area','Find the area ratio.',[("${f('A<sub>e</sub>','A*')} = ${f('1','M')} [${f('2','2.4')}(1 + 0.2M²)]³ = 1.569","k = 1.4.")]),
  ('Throat','Find the throat diameter.',[("d<sub>t</sub> = ${f('50','√1.569')} = 39.9 mm","")]),
  ('Flow','Maximum mass flow.',[("m = 0.0404 ${f('p<sub>0</sub>A*','√T<sub>0</sub>')} = 0.0404 × ${f('690000 × 0.001252','√311')}",""),("<div class='box'>m<sub>max</sub> = 1.98 kg/s, d<sub>t</sub> = 39.9 mm &nbsp; (Ans.)</div>","")])],
 "win(0,6,-3,3);frame();const F=x=>x<2?1+0.4*(2-x)**2:1+0.03*(x-2)**2*1.6;plot(F,wire,5,false,0,6);plot(x=>-F(x),wire,5,false,0,6);ln2(2,-1,2,1,mute,2,true);const x=(k*3)%6;pt(x,0,x<2?good:red,false,'');")

tail=src[src.index("def q(s): return"):]
for a,b in [("['math1']","['bfm']"),("head = ('<div class=\"tag\">Mathematics-I","head = ('<div class=\"tag\">Basic Fluid Mechanics"),("Mathematics-I April","Basic Fluid Mechanics October"),("AMIE Apr 2023","AMIE Oct 2024"),("April 2023","October 2024"),("[['apr2023', d['q']","[['2024', d['q']"),("'lessons/math1/' + d","'lessons/bfm/' + d"),("'lessons/math1/%s/lesson.html' % d","'lessons/bfm/%s/lesson.html' % d")]:
    tail=tail.replace(a,b)
exec(tail)
