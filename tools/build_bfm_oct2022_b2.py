# BFM Oct 2022, batch 2: Q4(b), Q5(c), Q6, Q7. Run from repo root.
s1=open('tools/build_bfm_apr2024_b1.py',encoding='utf-8').read()
exec(s1[:s1.index('# rheological diagram')].replace("['apr2024']","['oct2022']"))

add('bfz22-double-elbow','Q4(b)','Q4(b)','Forces on a double-exit elbow',
 'The elbow turns and splits the water; momentum change needs a force.','Pipe bends are anchored against this force.',
 [('Flow','Use continuity.',[("Q<sub>1</sub> = ${f('π','4')}(0.5)²(5) = 0.9817, Q<sub>2</sub> = ${f('π','4')}(0.18)²(10) = 0.2545 m³/s",""),("Q<sub>3</sub> = 0.7273 m³/s, V<sub>3</sub> = 23.15 m/s","")]),
  ('Pressure','Free jets are at atmospheric pressure.',[("p<sub>2</sub> = p<sub>3</sub> = 0 (gauge), p<sub>1</sub> = 25 kPa","The printed data do not satisfy Bernoulli exactly, so the jets are taken as free."),("p<sub>1</sub>A<sub>1</sub> = 4909 N downward","")]),
  ('X','Momentum in x, with R the force on the water.',[("R<sub>x</sub> = 1000 [0.7273 (23.15 cos45°) − 0.2545 (10)] = 9362 N","")]),
  ('Y','Momentum in y.',[("R<sub>y</sub> − 4909 = 1000 [−0.7273 (23.15 sin45°) − 0.9817 (−5)]",""),("R<sub>y</sub> = −2090 N","")]),
  ('Result','The force on the elbow is opposite to R.',[(box("F<sub>x</sub> = 9.36 kN (left), F<sub>y</sub> = 2.09 kN (up)"),"Resultant 9.59 kN.")])],
 "win(-4,4,-4,3);frame();ln2(0,3,0,0,wire,20);ln2(0,0,-3,0,wire,8);ln2(0,0,2.5,-2.5,wire,9);const t=(k/2)%1;pt(0,3-3*t,good,false,'1');pt(-3*t,0,good,false,'2');pt(2.5*t,-2.5*t,good,false,'3');ln2(0,0,-2,.5,red,4);tx('red: force on elbow',14,28,ink,14);")
add('bfz22-ship-model','Q5(c)','Q6(c)','Ship model: prototype speed and force',
 'With wave resistance only, the Froude numbers are equal.','Ship hulls are tested in towing tanks.',
 [('Law','Equate Froude numbers.',[("${f('V<sub>p</sub>','V<sub>m</sub>')} = √${f('L<sub>p</sub>','L<sub>m</sub>')} = √45",""),(box("V<sub>p</sub> = 1.5 × √45 = 10.06 m/s"),"")]),
  ('Force','Force goes as density, length squared and speed squared.',[("${f('F<sub>p</sub>','F<sub>m</sub>')} = 45<sup>3</sup> = 91 125","Sea water for both."),(box("F<sub>p</sub> = 25 × 91 125 = 2.28 MN"),"")])],
 "win(0,10,-2,4);frame();ln2(0,0,10,0,wire,3);const x=(k)%8;ln2(x,.3,x+2,.3,ink,5);ln2(x,.3,x+.4,-.5,ink,3);ln2(x+2,.3,x+1.6,-.5,ink,3);ln2(x+.4,-.5,x+1.6,-.5,ink,3);tx('model 1 : 45',14,28,ink,14);")
add('bfz22-galvanized-flow','Q6(a)','Q5(b)','Flow rate from a known pressure loss',
 'The pressure loss is shared by pipe friction and fittings.','Water supply lines are checked this way.',
 [('Head','Change the pressure loss into head.',[("h<sub>L</sub> = ${f('50','9.81')} = 5.097 m",""),("ΣK = 3(0.8) + 2 = 4.4, ε = 0.15 mm, ${f('ε','D')} = 0.001","")]),
  ('Equation','Add friction and minor losses.',[("5.097 = (${f('110 f','0.15')} + 4.4) ${f('V²','2g')}","")]),
  ('Iterate','Guess f, find V, check Re on the Moody chart.',[("f = 0.0205, V = 2.27 m/s, Re = 3.34 × 10<sup>5</sup>","The values agree.")]),
  ('Result','Flow rate.',[(box("Q = ${f('π','4')}(0.15)²(2.27) = 0.0401 m³/s"),"")])],
 "win(0,10,-1,7);frame();ln2(0,1,10,1,wire,10);ln2(0,6,10,3,good,3);pt((k*2)%10,1,red,false,'');tx('green: pressure head',14,28,ink,14);")
add('bfz22-nozzle-throat-exit','Q6(b)','Q7(b)','Converging-diverging nozzle: throat and exit',
 'The flow is sonic at the throat and supersonic at the exit.','Steam and rocket nozzles work like this.',
 [('Data','Write the data.',[("p<sub>0</sub> = 340 kPa, T<sub>0</sub> = 311 K, p<sub>e</sub> = 101.33 − 34 = 67.33 kPa, ṁ = 2.5 kg/s, k = 1.4","")]),
  ('Throat','Critical values at Mach one.',[(box("p* = 0.5283 p<sub>0</sub> = 179.6 kPa, T* = 259.2 K"),""),(box("V* = √(kRT*) = 322.7 m/s"),""),("ρ* = 2.415 kg/m³",""),(box("d* = 63.9 mm"),"from ṁ = ρAV")]),
  ('Exit','Expand fully to the receiver pressure.',[("T<sub>e</sub> = 311 (${f('67.33','340')})<sup>0.2857</sup> = 195.8 K, M<sub>e</sub> = 1.715",""),("V<sub>e</sub> = 481.1 m/s, ρ<sub>e</sub> = 1.198 kg/m³",""),(box("exit diameter = 74.3 mm"),"")])],
 "win(0,10,-3,3);frame();plot(x=>x<4?2.2-1.3*x/4:.9+.3*(x-4)/6,wire,4,false,0,10);plot(x=>-(x<4?2.2-1.3*x/4:.9+.3*(x-4)/6),wire,4,false,0,10);pt((k*3)%10,0,red,false,'');pt(4,.9,ink,false,'throat');")
add('bfz22-jet-inclined-plate','Q7(a)','Q4(b)','Jet on an inclined plate: force, power and efficiency',
 'Only the velocity normal to the plate is destroyed.','Impulse turbines use moving surfaces like this.',
 [('Data','Write the data.',[("a = ${f('π','4')}(0.05)² = 0.0019635 m², V = 30 m/s, θ = 40°, u = 20 m/s","")]),
  ('Fixed','Stationary plate.',[(box("(i) F<sub>n</sub> = ρaV² sinθ = 1136 N"),"")]),
  ('Moving','Use the relative velocity.',[(box("(ii) F<sub>n</sub> = ρa(V − u)² sinθ = 126.2 N"),"")]),
  ('Power','Take the force along the jet.',[("F<sub>x</sub> = F<sub>n</sub> sinθ = 81.1 N",""),(box("(iii) power = F<sub>x</sub>u = 1.62 kW"),""),(box("η = ${f('1622','½ρaV³')} = 6.12 %"),"")])],
 "win(0,10,-4,4);frame();const x=5+(k%2);ln2(x-2,-2,x+1.5,1.5,ink,6);ln2(0,0,x,0,good,6);pt((k*5)%x,0,red,false,'');ln2(x,0,x+1.5,1.5,good,3);")
add('bfz22-circular-max-discharge','Q7(b)','Q7(a)','Maximum discharge through a circular channel',
 'A circular channel carries most when it is not quite full.','Sewers are designed with this depth.',
 [('Meaning','Most economical section.',[("A section is most economical when it carries the greatest discharge for a given area, slope and lining, that is with least wetted perimeter.","")]),
  ('Condition','For maximum discharge with Chezy formula.',[("Q ∝ √(${f('A³','P')}) is greatest when 2θ = 308°, depth = 0.95 D = 2.09 m","")]),
  ('Geometry','Area and wetted perimeter.',[("A = ${f('r²','2')}(2θ − sin 2θ) = ${f('1.1²','2')}(5.376 + 0.788) = 3.729 m²",""),("P = r(2θ) = 5.913 m, R = 0.631 m","")]),
  ('Result','Chezy formula.',[("V = 60 √(0.631 × ${f('1','1500')}) = 1.230 m/s",""),(box("Q = AV = 4.59 m³/s"),"")])],
 "win(-1.5,1.5,-1.3,1.5);frame();plot(x=>-Math.sqrt(Math.max(0,1.21-x*x)),wire,5,false,-1.1,1.1);plot(x=>Math.sqrt(Math.max(0,1.21-x*x)),wire,2,false,-1.1,1.1);const h=.99+.04*Math.sin(k);ln2(-.48,h,.48,h,good,3);pt(0,0,ink,false,'r = 1.1 m');")

s2=open('tools/build_bfm_apr2023_b1.py',encoding='utf-8').read()
post=s1[s1.index('tail=src['):s1.index('# Q2(b) is the same')]
exec(post.replace('apr2024','oct2022').replace('Apr 2024','Oct 2022').replace('April 2024','October 2022'))

