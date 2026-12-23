# BFM Apr 2022, batch 1: numerical parts. Run from repo root.
s1=open('tools/build_bfm_apr2024_b1.py',encoding='utf-8').read()
exec(s1[:s1.index('# rheological diagram')].replace("['apr2024']","['apr2022']"))


def D(pts,note):
    path=''.join('ln2(%s,%s,%s,%s,wire,4);'%(*a,*b) for a,b in zip(pts,pts[1:]))
    return "win(0,10,0,6);frame();"+path+"const p=%s,t=(k/2)%%(p.length-1),i=Math.floor(t),u=t-i;pt(p[i][0]+u*(p[i+1][0]-p[i][0]),p[i][1]+u*(p[i+1][1]-p[i][1]),red,false,'');tx('%s',14,28,ink,14);"%(json.dumps(pts),note)
def A(folder,q,like,title,hint,real,steps,draw):
    add(folder,q,like,title,hint,real,[(t,t+'.',[(l,'') for l in ls]) for t,ls in steps],draw)

A('bfy22-shaft-speed','Q1(a)','Q4(b)','Shaft speed and power from the torque','The oil film resists the rotation.','Journal bearings work this way.',
 [('Force',["<u>Given:</u> d = 70 mm, D = 72 mm, L = 0.8 m, μ = 0.25 N·s/m², T = 1.3 N·m, y = 1 mm","F = ${f('T','d/2')} = 37.14 N"]),
  ('Velocity',["τ = ${f('F','πdL')} = 211.1 N/m² = μ ${f('V','y')}","V = 0.845 m/s"]),
  ('Result',[box("N = ${f('60V','πd')} = 230 rpm"),box("P = FV = 31.4 W")])],D([[1,3],[9,3]],'oil film'))
A('bfy22-atmosphere','Q1(b)','Q1(c)','Pressure at 7.6 km by three assumptions','The density law changes the answer.','Aviation uses such atmosphere models.',
 [('No density change',["ρ<sub>0</sub> = ${f('101300','287 × 288.15')} = 1.225 kg/m³",box("(i) p = 101.3 − 1.225 × 9.81 × 7.6 = 9.97 kPa")]),
  ('Isothermal',[box("(ii) p = 101.3 e<sup>−gz/RT</sup> = 41.12 kPa")]),
  ('Adiabatic',[box("(iii) p = 101.3 (1 − ${f('0.4 gz','1.4 RT')})<sup>3.5</sup> = 35.72 kPa")])],D([[1,.5],[2,2],[4,3.5],[9,5.5]],'height'))
A('bfy22-air-manometer','Q1(c)','Q2(b)','Air pressure from two U tubes','Start at the open end and walk back.','Multi-tube gauges measure larger pressures.',
 [('Second U tube',["Open end at 460 mm: h = 0 (metres of water)","At mercury level 200 mm: h = 13.6 (0.46 − 0.20) = 3.536 m"]),
  ('Water bend',["Up to level 300 mm: h = 3.536 − (0.30 − 0.20) = 3.436 m"]),
  ('First U tube',["Down to level 100 mm: h = 3.436 + 13.6 (0.30 − 0.10) = 6.156 m"]),
  ('Result',[box("p<sub>air</sub> = 9.81 × 6.156 = 60.39 kPa (gauge)")])],D([[1,4],[3,1],[4,3],[6,3],[7,2],[9,5]],'air to open end'))
A('bfy22-gate-weight','Q2(a)','Q4(a)','Gate weight and stability','Water moment equals weight moment about the hinge.','Counterweighted flap gates use this.',
 [('Force',["F = γ h<sub>c</sub> A = 9.81 × (1 × sin45°) × (2 × 1.2) = 16.65 kN","acts ${f('2','3')} × 2 = 1.333 m from the hinge"]),
  ('Moments',["W × 2 = 16.65 × 1.333",box("W = 11.10 kN")]),
  ('Stability',["On a small opening the gate gets steeper, so the water moment grows.","The arm of W does not grow.",box("The equilibrium is unstable")])],D([[3,1],[6,4],[9,4]],'hinge at water surface'))
A('bfy22-rotating-tank','Q2(b)','Q3(b)','Rotating open tank: speed and base pressures','The wall rises as much as the centre falls.','Centrifugal casting uses this surface.',
 [('No spilling',["Rise = 2.0 − 1.5 = 0.5 m, so paraboloid height = 1.0 m","${f('ω²(0.5)²','2g')} = 1.0",box("(i) ω = 8.86 rad/s")]),
  ('At 6 rad/s',["z = ${f('36 × 0.25','19.62')} = 0.459 m","centre depth = 1.5 − 0.229 = 1.271 m, edge depth = 1.729 m",box("p<sub>C</sub> = 12.46 kPa, p<sub>D</sub> = 16.97 kPa")])],D([[2,5],[3.5,3],[5,2.3],[6.5,3],[8,5]],'free surface'))
A('bfy22-jet-plate','Q3(b)','Q4(b)','Power from a jet on a moving inclined plate','Use the velocity relative to the plate.','Turbine blades move away from the jet.',
 [('Force',["a = 0.002376 m²","F<sub>n</sub> = ρa(V − u)² sinθ = 1000 × 0.002376 × 10² × sin40° = 152.7 N","F<sub>x</sub> = F<sub>n</sub> sinθ = 98.2 N"]),
  ('Result',[box("P = F<sub>x</sub>u = 98.2 × 20 = 1.96 kW"),box("η = ${f('1964','½ρaV³')} = 6.12 %")])],D([[0,3],[5,3],[7,5]],'jet and plate'))
A('bfy22-ideal-flow','Q4(a)','Q5(b)','Ideal flow rate through a contracting pipe','The piezometers give the change of piezometric head.','Venturi meters measure flow this way.',
 [('Reading',["<u>Assumed:</u> 1.2 m is the difference of piezometric head between A and B; check the dimension on the figure."]),
  ('Continuity',["V<sub>B</sub> = (${f('200','100')})² V<sub>A</sub> = 4 V<sub>A</sub>"]),
  ('Bernoulli',["${f('(16 − 1) V<sub>A</sub>²','2g')} = 1.2 ⇒ V<sub>A</sub> = 1.253 m/s",box("Q = 0.0394 m³/s")])],D([[1,4],[5,3],[6.5,2.3],[9,1.7]],'A to B'))
A('bfy22-floating-log','Q4(b)','Q4(a)','Stability of bodies and depth of a floating log','A floating log displaces its own weight.','Timber rafting and pontoons.',
 [('Submerged body',["Stable if the centre of buoyancy B is above G, unstable if below, neutral if they coincide."]),
  ('Floating body',["Stable if the metacentre M is above G, unstable if below, neutral if M is at G."]),
  ('Area',["Immersed area = 0.425 × circle","θ − sinθ = 2π × 0.425 = 2.670 ⇒ θ = 166.4°"]),
  ('Result',[box("depth = r (1 − cos ${f('θ','2')}) = 0.882 m")])],D([[1,3],[9,3]],'water surface'))
A('bfy22-inclined-pipe','Q5(b)','Q5(b)','Diameter of an inclined oil pipe with fittings','Guess D, find f, and correct D.','Pipeline sizing.',
 [('Head',["h<sub>L</sub> = ${f('2400','0.72 × 9.81')} + 15 = 354.8 m","<u>Assumed:</u> 2400 kPa is gauge; L = 910 m and drop 15 m from the figure."]),
  ('Equation',["354.8 = (${f('910 f','D')} + 16.7) ${f('V²','2g')}, V = ${f('0.3183','D²')}","ΣK = 3(0.9) + 4 + 10 = 16.7, ε = 0.15 mm"]),
  ('Result',["f = 0.0185, V = 8.25 m/s",box("D = 0.196 m (use 200 mm)")])],D([[1,4],[9,2]],'(1) to (2)'))
A('bfy22-model-drag','Q6(b)','Q6(c)','Model velocity in water and prototype drag','Equal Reynolds numbers give similarity.','Wind and water tunnel testing.',
 [('Velocity',["Same model: ${f('V<sub>w</sub>','ν<sub>w</sub>')} = ${f('V<sub>a</sub>','ν<sub>a</sub>')}",box("V<sub>w</sub> = 55 × ${f('1.1','14.4')} = 4.20 m/s")]),
  ('Drag',["<u>Assumed:</u> ρ<sub>a</sub> = 1.2, ρ<sub>w</sub> = 1000 kg/m³","${f('F<sub>p</sub>','F<sub>m</sub>')} = ${f('ρ<sub>a</sub>ν<sub>a</sub>²','ρ<sub>w</sub>ν<sub>w</sub>²')}",box("F<sub>p</sub> = 2.06 N")])],D([[0,3],[10,3]],'flow past the model'))
A('bfy22-trapezoidal-manning','Q6(c)','Q7(a)','Cheapest trapezoidal channel by Manning formula','The best trapezoid is half a hexagon.','Irrigation canals.',
 [('Best shape',["side slope 1/√3 horizontal to 1 vertical, b = ${f('2y','√3')}, A = √3 y², R = ${f('y','2')}"]),
  ('Manning',["18 = ${f('1','0.019')} × √3 y² × (${f('y','2')})<sup>2/3</sup> × √(1/2400)","y<sup>8/3</sup> = 15.36"]),
  ('Result',[box("y = 2.79 m, b = 3.22 m")])],D([[1,5],[3,1],[7,1],[9,5]],'channel section'))
A('bfy22-orificemeter','Q7(b)','Q5(a)','Gasoline flow through an orificemeter','Convert the mercury reading into gasoline head.','Fuel metering.',
 [('Head',["h = 0.10 (${f('13600','780')} − 1) = 1.644 m"]),
  ('Formula',["a = 7.069 × 10<sup>−4</sup> m², β = ${f('3','4')}","Q = C<sub>d</sub> a √(${f('2gh','1 − β<sup>4</sup>')})"]),
  ('Result',[box("Q = 0.00316 m³/s = 3.16 L/s")])],D([[0,3],[4,3],[5,2.5],[6,3],[10,3]],'orifice'))

s2=open('tools/build_bfm_apr2023_b1.py',encoding='utf-8').read()
post=s1[s1.index('tail=src['):s1.index('# Q2(b) is the same')]
exec(post.replace('apr2024','apr2022').replace('Apr 2024','Apr 2022').replace('April 2024','April 2022'))

