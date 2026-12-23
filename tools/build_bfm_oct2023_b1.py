# BFM Oct 2023, batch 1 (Q1-Q4). Reuses the helpers and page fixes of the Apr 2024 builder. Run from repo root.
s1=open('tools/build_bfm_apr2024_b1.py',encoding='utf-8').read()
exec(s1[:s1.index('# rheological diagram')].replace("['apr2024']","['oct2023']"))

add('bfo23-shaft-viscosity','Q1(a)','Q1(b)','Oil viscosity from the torque on a rotating shaft',
 'The oil film resists the rotating shaft.','Viscometers measure viscosity in this way.',
 [('Data','Write the data and film thickness.',[("<u>Given:</u> d<sub>1</sub> = 90 mm, d<sub>2</sub> = 91.5 mm, N = 60 rpm, L = 0.8 m, T = 1.5 N·m",""),("h = ${f('91.5 − 90','2')} = 0.75 mm, ω = ${f('2π × 60','60')} = 6.283 rad/s","")]),
  ('Torque','Torque equals shear force times radius.',[("τ = μ ${f('ωr','h')}, &nbsp; T = τ (2πrL) r = ${f('2πμωr³L','h')}","Linear velocity profile in a thin film.")]),
  ('Solve','Solve for viscosity.',[("μ = ${f('1.5 × 0.00075','2π × 6.283 × 0.045³ × 0.8')}",""),(box("μ = 0.391 N·s/m² = 3.91 poise"),"")])],
 "win(-4,4,-4,4);frame();const C=(r,col,w)=>{for(let i=0;i<60;i++){const a=i*Math.PI/30,b=a+Math.PI/30;ln2(r*Math.cos(a),r*Math.sin(a),r*Math.cos(b),r*Math.sin(b),col,w)}};C(3,wire,8);C(2.5,good,4);ln2(0,0,2.5*Math.cos(k*3),2.5*Math.sin(k*3),red,3);tx('oil in the annular gap',14,28,ink,14);")
add('bfo23-manometer-a-b','Q1(b)','Q2(b)','Pressure difference between two chambers with an inclined limb',
 'Only vertical heights matter.','Inclined manometer limbs make small differences easy to read.',
 [('Levels','Take the equal pressure level C D.',[("p<sub>C</sub> = p<sub>D</sub> (same level, continuous mercury)",""),("Vertical rise of mercury in right limb = 450 + 190 sin 30° = 545 mm",""),("Vertical rise of oil up to B = 190 sin 30° = 95 mm","Inclined lengths give vertical height on multiplying by sin 30°.")]),
  ('Left','Go from A down to C.',[("p<sub>C</sub> = p<sub>A</sub> + 9.81 × 0.29","Water.")]),
  ('Right','Go from B down to D.',[("p<sub>D</sub> = p<sub>B</sub> + 9.81 (0.85 × 0.095 + 13.6 × 0.545)","Oil, then mercury.")]),
  ('Result','Subtract.',[("p<sub>A</sub> − p<sub>B</sub> = 9.81 (0.081 + 7.412 − 0.29)",""),(box("p<sub>A</sub> − p<sub>B</sub> = 70.66 kPa"),"")])],
 "win(0,10,-2,8);frame();ln2(1,3,3,3,good,8);ln2(3,3,3,1,good,8);ln2(3,1,3,0,ink,8);ln2(3,0,5,0,ink,8);ln2(5,0,5,4.5,ink,8);ln2(5,4.5,6.4,5.5,ink,8);ln2(6.4,5.5,8,6.6,red,8);ln2(2,1,6,1,mute,2,true);pt(1,3,good,false,'A');pt(8,6.6,red,false,'B');pt(3,1,ink,false,'C');pt(5,1,ink,false,'D');")
add('bfo23-fluid-definitions','Q1(c)','Q1(b)','Specific weight, specific gravity, absolute pressure, compressible flow',
 'Four basic terms.','These words appear in every fluid calculation.',
 [('Weight','Define specific weight and specific gravity.',[("(i) <b>Specific weight</b> γ: weight per unit volume, γ = ρg; water 9.81 kN/m³.",""),("(ii) <b>Specific gravity</b> s: ratio of the density of a fluid to that of water at 4 °C; no unit.","Mercury s = 13.6.")]),
  ('Pressure','Define absolute pressure and compressible flow.',[("(iii) <b>Absolute pressure:</b> pressure measured above perfect vacuum, p<sub>abs</sub> = p<sub>atm</sub> + p<sub>gauge</sub>.",""),("(iv) <b>Compressible flow:</b> flow in which density changes significantly, usually Mach number &gt; 0.3.","Example: high speed gas flow in nozzles.")])],
 "win(0,10,0,10);frame();ln2(0,2,10,2,mute,2,true);ln2(0,5,10,5,wire,3);ln2(3,2,3,5,wire,3);ln2(3,5,3,8,good,3);ln2(6,2,6,8+0.5*Math.sin(k*2),red,3);tx('vacuum (dashed), atmosphere (orange)',14,28,ink,14);")
add('bfo23-bernoulli-newton','Q2(a)','Q1(b)','Bernoulli equation from Newton second law',
 'Forces on a small element change its speed.','Every flow meter is based on this equation.',
 [('Element','Take an element on a streamline.',[("<u>Assumed:</u> steady, incompressible, frictionless flow along a streamline.",""),("Element: area dA, length ds, mass ρ dA ds, with cos θ = ${f('dz','ds')}","")]),
  ('Newton','Apply force equals mass times acceleration.',[("p dA − (p + dp) dA − ρg dA ds cos θ = ρ dA ds V ${f('dV','ds')}",""),("${f('dp','ρ')} + g dz + V dV = 0","Euler equation.")]),
  ('Integrate','Integrate along the streamline.',[(box("${f('p','γ')} + ${f('V²','2g')} + z = constant"),"")]),
  ('Energy','Why is it an energy equation?',[("Each term is energy per unit weight (N·m/N = m): pressure energy, kinetic energy and potential energy. Their sum is conserved, so it is an <b>energy equation</b>.","")]),
  ('Momentum','Why is it also a momentum equation?',[("It comes from integrating Newton's second law (rate of change of momentum = net force) along the streamline, so it is also a <b>momentum equation</b>.","")])],
 "win(-4,4,-4,4);frame();const F=x=>0.35*x;plot(F,mute,2,false,-4,4);const x=(k*2)%5-2.5;ln2(x-0.6,F(x-0.6),x+0.6,F(x+0.6),wire,16);ln2(x-1.8,F(x-1.8),x-0.6,F(x-0.6),good,3);ln2(x+1.8,F(x+1.8),x+0.6,F(x+0.6),red,3);ln2(x,F(x),x,F(x)-1.8,red,3);")
add('bfo23-inclined-surface','Q3(a)','Q4(a)','Hydrostatic force on an inclined plane surface',
 'Pressure grows with depth, so the force acts low.','Dam gates and tank walls are designed with this.',
 [('Setup','Set up the inclined surface.',[("Plane area A inclined at θ to the free surface. y is measured along the plane from the line where it meets the surface.","Depth h = y sin θ.")]),
  ('Force','Add the force on small strips.',[("dF = γh dA = γ y sin θ dA",""),("F = γ sin θ ∫y dA = γ sin θ ȳ A",""),(box("F = γ h̄ A"),"h̄ = depth of the centre of gravity.")]),
  ('Moment','Take moments to find the centre of pressure.',[("F y<sub>p</sub> = ∫ y dF = γ sin θ ∫y² dA = γ sin θ I<sub>O</sub>",""),("I<sub>O</sub> = I<sub>G</sub> + Aȳ²","Parallel axis theorem.")]),
  ('Position','Find the position.',[("y<sub>p</sub> = ȳ + ${f('I<sub>G</sub>','Aȳ')}",""),(box("h<sub>p</sub> = h̄ + ${f('I<sub>G</sub> sin²θ','A h̄')}"),"")]),
  ('Below','Show it is below the centre of gravity.',[("I<sub>G</sub>, A, h̄ and sin²θ are all positive, so h<sub>p</sub> &gt; h̄. The centre of pressure is <b>below</b> the centre of gravity. (Proved)","They coincide only for a horizontal surface.")])],
 "win(0,10,0,10);frame();ln2(0,9,10,9,good,2);ln2(1,9,8,2,wire,7);for(let i=1;i<7;i++){const x=1+i,y=9-i,L=0.35*i*(1+0.1*Math.sin(k*3));ln2(x+L,y+L,x,y,red,2)}pt(4.5,5.5,ink,false,'G');pt(5.4,4.6,red,false,'P');")
add('bfo23-curved-gate','Q3(b)','Q4(a)','Resultant force on a curved gate',
 'The resultant passes through the centre of the arc.','Curved gates are used on spillways and tanks.',
 [('Data','Read the gate.',[("<u>Read from figure:</u> AB is a quarter circle of radius 2 m with centre E; B is 2 m and A is 4 m below water; width 1 m.","")]),
  ('Horizontal','Force on the vertical projection.',[("F<sub>H</sub> = γh̄A = 9.81 × 3 × (2 × 1) = 58.86 kN (to the left)",""),("Acts at 3 + ${f('2³/12','3 × 2')} = 3.111 m below the surface","")]),
  ('Vertical','Weight of water above the arc.',[("Area = 2 × 2 + ${f('π × 2²','4')} = 7.142 m²",""),("F<sub>V</sub> = 9.81 × 7.142 = 70.06 kN (downward)",""),("x̄ = ${f('4 × 1 + 3.142 × 0.849','7.142')} = 0.933 m left of DE","")]),
  ('Resultant','Combine the two forces.',[(box("R = √(58.86² + 70.06²) = 91.50 kN"),""),(box("θ = tan<sup>−1</sup> ${f('70.06','58.86')} = 49.96° below horizontal"),""),("It passes through E and cuts the gate 3.53 m below the surface, 1.29 m left of DE.","")])],
 "win(-4,1,-4.5,0.8);frame();ln2(-3,0,0,0,good,2);ln2(-2,0,-2,-2,wire,8);for(let i=0;i<30;i++){const a=Math.PI+i*Math.PI/60,b=a+Math.PI/60;ln2(2*Math.cos(a),-2+2*Math.sin(a),2*Math.cos(b),-2+2*Math.sin(b),wire,6)}ln2(-3,-4,1,-4,ink,3);const L=1+0.08*Math.sin(k*3);ln2(0,-2,-1.287*L,-2-1.531*L,red,3);pt(0,-2,ink,false,'E');pt(-2,-2,ink,false,'B');pt(0,-4,ink,false,'A');pt(-1.287,-3.53,red,false,'R');")
add('bfo23-hinged-timber','Q4(a)','Q4(a)','Angle of a hinged floating timber',
 'As water rises, the timber stands up.','Float controlled gates work like this.',
 [('Data','Write the data.',[("<u>Given:</u> 152 mm × 152 mm × 3.6 m timber, W = 670 N, hinge 2.1 m below water",""),("Submerged length = l, F<sub>B</sub> = 9810 × 0.152² × l = 226.65 l N","")]),
  ('Moment','Take moments about the hinge.',[("226.65 l × ${f('l','2')} cos θ = 670 × 1.8 cos θ",""),("l = 3.262 m","")]),
  ('Angle','Find the inclination.',[("sin θ = ${f('2.1','3.262')}",""),(box("θ = 40.1° with the horizontal"),"")]),
  ('Vertical','Find the depth for standing vertically.',[("The timber becomes vertical when sin θ = 1, that is, depth = l.",""),(box("It stands vertically for depth above 3.26 m"),"")])],
 "win(-1,5,-0.5,4.5);frame();const h=1.2+2.6*(0.5+0.5*Math.sin(k*0.7)),s=Math.min(1,h/3.262),c2=Math.sqrt(1-s*s);ln2(0,h,5,h,good,3);ln2(0,0,3.6*c2,3.6*s,wire,9);pt(0,0,ink,false,'hinge');tx('depth = '+h.toFixed(2)+' m',14,28,ink,14);")
add('bfo23-u-tube-rotation','Q4(b)','Q3(b)','Rotating U tube with zero pressure at two points',
 'Equal pressure at equal level means equal radius.','Centrifugal effects are used in tachometers.',
 [('Data','State the condition used.',[("<u>Assumed:</u> the pressure is zero at the midpoint of the horizontal tube and at A (the printed words seem to miss \"midpoint\"). C is open, so p<sub>C</sub> = 0.",""),("In rotation: ${f('p','γ')} = ${f('ω²r²','2g')} − z + constant","")]),
  ('Axis','Locate the axis.',[("Midpoint and A are at the same level with equal pressure, so they have equal radius.",""),(box("Axis is 45 cm from limb C (15 cm from limb AB)"),"")]),
  ('Speed','Compare C and A.',[("0 = ${f('ω² (0.45² − 0.15²)','2 × 9.81')} − 0.3",""),(box("ω = 5.72 rad/s"),"")]),
  ('B','Find the pressure at B.',[("B is at the same radius as A and 0.3 m higher",""),(box("p<sub>B</sub> = −9.81 × 0.3 = −2.94 kPa (gauge)"),"")])],
 "win(-0.2,0.8,-0.2,0.6);frame();ln2(0,0.3,0,0,wire,9);ln2(0,0,0.6,0,wire,9);ln2(0.6,0,0.6,0.3,wire,9);ln2(0.45,-0.1,0.45,0.5,red,2,true);pt(0,0.3,ink,false,'C');pt(0.6,0.3,ink,false,'B');pt(0.6,0,good,false,'A');pt(0.3,0,good,false,'mid');pt(0.45+0.12*Math.sin(k*3),0.42,red,false,'');")

post=s1[s1.index('tail=src['):s1.index('# Q2(b) is the same')]
for a,b in [('apr2024','oct2023'),('Apr 2024','Oct 2023'),('April 2024','October 2023'),('Basic Fluid Mechanics April','Basic Fluid Mechanics October'),('("Mathematics-I April","Basic Fluid Mechanics October")','("Mathematics-I April","Basic Fluid Mechanics October")')]:
    post=post.replace(a,b)
exec(post)
