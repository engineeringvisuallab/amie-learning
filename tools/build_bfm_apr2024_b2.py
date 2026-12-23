# BFM Apr 2024, batch 2 (Q5-Q7). Reuses the helpers and page fixes of batch 1. Run from repo root.
s1=open('tools/build_bfm_apr2024_b1.py',encoding='utf-8').read()
exec(s1[:s1.index('# rheological diagram')])

VN=("<svg viewBox='0 0 340 250' style='width:100%;max-width:380px;background:#fff'><g fill='none' stroke='#111' stroke-width='2'>"
 "<path d='M10 30H60L120 52H150L250 30H330M10 90H60L120 68H150L250 90H330'/>"
 "<path d='M10 140H330M10 210H330M150 140V163M150 187V210'/>"
 "<path d='M10 152C90 152 130 165 150 163C165 168 175 168 185 168C220 168 240 152 330 152M10 198C90 198 130 185 150 187C165 182 175 182 185 182C220 182 240 198 330 198' stroke='#1565c0' stroke-dasharray='5 4'/></g>"
 "<g stroke='#c62828' stroke-width='3'><path d='M40 30V12M135 52V12M120 140V122M185 140V122'/></g>"
 "<g font-size='11' fill='#111'><text x='16' y='104'>inlet</text><text x='120' y='104'>throat</text><text x='200' y='104'>diverging cone</text><text x='240' y='20'>Venturimeter</text>"
 "<text x='100' y='226'>orifice plate</text><text x='180' y='226'>vena contracta</text><text x='130' y='244'>Orificemeter</text></g></svg>")

add('bfa24-laminar-friction','Q5(a)','Q5(b)','Laminar pipe flow: velocity and friction factor 64/Re',
 'The same pressure drop is written two ways.','Lubricating oil lines are sized with f = 64/Re.',
 [('Balance','Balance pressure and shear on a cylinder of fluid.',[("Steady laminar flow, pipe radius R. For a cylinder of radius r and length L:",""),("Δp πr² = τ 2πrL, &nbsp; τ = −μ ${f('du','dr')}","")]),
  ('Velocity','Integrate to get the velocity.',[("du = −${f('Δp','2μL')} r dr, &nbsp; u = 0 at r = R",""),(box("u = ${f('Δp','4μL')} (R² − r²)"),"")]),
  ('Average','Find the average velocity.',[("Q = ∫<sub>0</sub><sup>R</sup> u 2πr dr = ${f('πΔp R⁴','8μL')}",""),("V = ${f('Q','πR²')} = ${f('Δp D²','32μL')} ⇒ h<sub>f</sub> = ${f('Δp','γ')} = ${f('32μVL','ρgD²')}","D = 2R.")]),
  ('Factor','Compare with the Darcy equation.',[("Darcy-Weisbach: h<sub>f</sub> = f ${f('L','D')} ${f('V²','2g')}",""),("f ${f('LV²','2gD')} = ${f('32μVL','ρgD²')} ⇒ f = ${f('64μ','ρVD')}",""),(box("f = ${f('64','Re')}"),"Re = ρVD/μ.")])],
 "win(0,3000,0,0.12);frame();plot(x=>64/x,wire,4,false,550,2000);const x=1250+700*Math.sin(k);pt(x,64/x,red,false,'');tx('f = 64/Re,  Re = '+x.toFixed(0),14,28,ink,14);")
add('bfa24-oil-pipe-diameter','Q5(b)','Q5(b)','Diameter of an inclined oil pipe',
 'Pressure and height together are spent in friction.','Oil pipelines are sized by this trial method.',
 [('Data','Write the data.',[("<u>Given:</u> Q = 0.25 m³/s, L = 910 m, p<sub>1</sub> = 2500 kPa, p<sub>2</sub> = 0, s = 0.75, μ = 2.9 × 10<sup>−4</sup> Pa·s",""),("<u>Assumed:</u> from the figure z<sub>1</sub> − z<sub>2</sub> = 15 m, flow 1 to 2; galvanized pipe ε = 0.15 mm.","")]),
  ('Energy','Apply the energy equation. Velocity heads cancel.',[("h<sub>f</sub> = ${f('p<sub>1</sub>','γ')} + (z<sub>1</sub> − z<sub>2</sub>) = ${f('2500','0.75 × 9.81')} + 15 = 354.8 m",""),("h<sub>f</sub> = ${f('8fLQ²','π²gD⁵')} ⇒ D⁵ = 0.01324 f","")]),
  ('Trial','Guess f, find D, then check f.',[("Trial f = 0.016 ⇒ D = 0.184 m; Re = ${f('4ρQ','πμD')} ≈ 4.5 × 10<sup>6</sup>, ε/D = 0.0008 ⇒ f = 0.0186",""),("f = 0.0186 ⇒ D = 0.190 m; Re = 4.34 × 10<sup>6</sup>, ε/D = 0.00079 ⇒ f = 0.0186 (agrees)","")]),
  ('Result','State the diameter.',[(box("D = 0.19 m = 190 mm"),"Choose the next standard size in practice.")])],
 "win(0,10,0,10);frame();ln2(1,8,9,3,wire,14);ln2(1,3,9,3,mute,2,true);ln2(1,3,1,8,red,2,true);const s=(k*3)%8;pt(1+s,8-s*5/8,good,false,'');pt(1,8,ink,false,'1');pt(9,3,ink,false,'2');")
add('bfa24-nozzle-pi','Q6(b)','Q6(c)','Buckingham pi theorem for the velocity through a nozzle',
 'Six variables become three groups.','Nozzle test results for one fluid can be used for another.',
 [('Count','Count variables and dimensions.',[("V = f(H, D, μ, ρ, g); n = 6",""),("V [LT<sup>−1</sup>], H [L], D [L], μ [ML<sup>−1</sup>T<sup>−1</sup>], ρ [ML<sup>−3</sup>], g [LT<sup>−2</sup>]; m = 3",""),("Number of π terms = 6 − 3 = 3. Repeating variables: ρ, D, g","They contain M, L, T and do not form a group themselves.")]),
  ('Pi one','First group with velocity.',[("π<sub>1</sub> = ρ<sup>a</sup> D<sup>b</sup> g<sup>c</sup> V: M: a = 0; T: −2c − 1 = 0; L: −3a + b + c + 1 = 0",""),("c = −½, b = −½ ⇒ π<sub>1</sub> = ${f('V','√(gD)')}","")]),
  ('Pi two','Second group with head.',[("π<sub>2</sub> = ρ<sup>a</sup> D<sup>b</sup> g<sup>c</sup> H = ${f('H','D')}","")]),
  ('Pi three','Third group with viscosity.',[("M: a + 1 = 0; T: −2c − 1 = 0; L: −3a + b + c − 1 = 0",""),("a = −1, c = −½, b = −3/2 ⇒ π<sub>3</sub> = ${f('μ','ρ D<sup>3/2</sup> g<sup>1/2</sup>')}","")]),
  ('Relation','Write the relationship.',[(box("V = √(gD) φ(${f('H','D')}, ${f('μ','ρ√(gD³)')})"),""),("Equivalent form: V = √(2gH) φ′(D/H, μ/ρVH)","")])],
 "win(0,10,0,10);frame();['V','H','D','μ','ρ','g'].forEach((s,i)=>pt(1+((i%2)*1.2),8.5-i*1.4,wire,false,s));ln2(4,5,6,5,mute,3);[['π1',7.5],['π2',5],['π3',2.5]].forEach((q,i)=>pt(8+0.4*Math.sin(k*2+i),q[1],red,false,q[0]));")
add('bfa24-model-drag','Q6(c)','Q6(c)','Aeroplane model: velocity in water and prototype drag',
 'Equal Reynolds number makes the flows similar.','Aircraft are tested in wind and water tunnels this way.',
 [('Condition','Use Reynolds similarity.',[("Scale 1 : 80, V<sub>a</sub> = 60 m/s, ν<sub>a</sub> = 14.4 × 10<sup>−6</sup>, ν<sub>w</sub> = 1.1 × 10<sup>−6</sup> m²/s",""),("Same model: ${f('V<sub>w</sub> l','ν<sub>w</sub>')} = ${f('V<sub>a</sub> l','ν<sub>a</sub>')}","")]),
  ('Velocity','Find the velocity in water.',[(box("V<sub>w</sub> = 60 × ${f('1.1','14.4')} = 4.58 m/s"),"")]),
  ('Drag law','Compare drag using similarity.',[("F ∝ ρV²L² = ρν²Re²; model and prototype have equal Re",""),("${f('F<sub>p</sub>','F<sub>m</sub>')} = ${f('ρ<sub>a</sub>','ρ<sub>w</sub>')} (${f('ν<sub>a</sub>','ν<sub>w</sub>')})²","<u>Assumed:</u> ρ_air = 1.2, ρ_water = 1000 kg/m³.")]),
  ('Result','Substitute.',[(box("F<sub>p</sub> = 10 × 0.0012 × (13.09)² = 2.06 N"),"")])],
 "win(0,10,0,10);frame();const P=(y,s,col)=>{ln2(5-s,y,5+s,y,col,6);ln2(5,y,5-s*0.6,y+s*0.5,col,4);ln2(5,y,5-s*0.6,y-s*0.5,col,4)};P(7,1.5,wire);P(3,1.5,good);for(let i=0;i<5;i++){pt((i*2+k*6)%10,7+1.2,mute,false,'');pt((i*2+k*0.5)%10,3+1.2,good,false,'')}tx('top: air (fast), bottom: water (slow)',14,28,ink,14);")
add('bfa24-venturi-orifice','Q7(a)','Q6(a)','Venturimeter and orificemeter compared',
 'Both speed up the flow to make a pressure difference.','Water supply and industry use both to measure discharge.',
 [('Sketch','Draw both meters.',[(VN,"Red lines are the pressure tappings.")]),
  ('Construction','Compare their construction.',[("<b>Venturimeter:</b> converging cone (about 20°), throat and long diverging cone (5° to 7°).",""),("<b>Orificemeter:</b> a thin plate with a sharp-edged hole fixed between flanges.","")]),
  ('Performance','Compare losses and coefficient.',[("C<sub>d</sub>: venturi 0.96 to 0.99; orifice 0.60 to 0.65",""),("Head loss: venturi small (gradual recovery); orifice large (sudden expansion).",""),("Cost and space: venturi costly and long; orifice cheap, compact and easy to change.",""),("Both: Q = C<sub>d</sub> ${f('A<sub>1</sub>A<sub>2</sub>','√(A<sub>1</sub>² − A<sub>2</sub>²)')} √(2gh)","")])],
 "win(0,10,-3,3);frame();const F=x=>x<2?2:x<4?2-(x-2)*0.6:x<5?0.8:Math.min(2,0.8+(x-5)*0.3);plot(F,wire,5,false,0,10);plot(x=>-F(x),wire,5,false,0,10);const x=(k*3)%10;pt(x,0,x>3.5&&x<6?red:good,false,'');ln2(1,2,1,2.8,red,4);ln2(4.5,0.8,4.5,2.8,red,4);")
add('bfa24-critical-chezy','Q7(b)','Q7(a)','Critical flow and velocity in an open channel',
 'Weight pulls the water down the slope; friction holds it.','River and canal velocities are estimated with the Chezy formula.',
 [('Critical','Define critical flow.',[("<u>Critical flow:</u> flow with minimum specific energy for a given discharge; Froude number V/√(gD) = 1.","Q²T/(gA³) = 1. Fr < 1 subcritical, Fr > 1 supercritical.")]),
  ('Forces','Balance forces in steady uniform flow.',[("Depth and velocity are constant, so there is no acceleration.",""),("Weight component = wall friction: γAL sin θ = τ<sub>0</sub> P L",""),("sin θ ≈ i (bed slope), m = A/P ⇒ τ<sub>0</sub> = γ m i","")]),
  ('Friction','Friction stress varies with velocity squared.',[("τ<sub>0</sub> = k V²","k is a friction constant.")]),
  ('Chezy','Solve for velocity.',[("V = √(${f('γ','k')}) √(mi)",""),(box("V = C √(mi) &nbsp; (Chezy formula)"),"C = √(γ/k); Manning: C = m^(1/6)/n.")])],
 "win(0,10,0,10);frame();ln2(0,6,10,3,ink,5);ln2(0,8.5,10,5.5,wire,3);for(let i=0;i<5;i++){const x=(i*2+k*4)%10;pt(x,7.2-0.3*x,good,false,'')}ln2(5,6,5,3,red,3);tx('weight component = bed friction',14,28,ink,14);")
add('bfa24-duct-stagnation','Q7(c)','Q7(b)','Mass flow and stagnation values of air in a duct',
 'Bringing the air to rest raises temperature and pressure.','Aircraft and gas pipelines use stagnation readings.',
 [('Data','Find density and area.',[("p = 3 × 10<sup>5</sup> Pa, T = 550 K, V = 210 m/s, d = 0.31 m, R = 287 J/kg·K, k = 1.39",""),("ρ = ${f('p','RT')} = 1.901 kg/m³, A = 0.07548 m²","")]),
  ('Flow','Mass flow is the same in both treatments.',[(box("m = ρAV = 30.12 kg/s"),""),("c = √(kRT) = 468.4 m/s",""),(box("M = ${f('210','468.4')} = 0.448"),"")]),
  ('Compressible','Stagnation values for compressible flow.',[("c<sub>p</sub> = ${f('kR','k − 1')} = 1022.9 J/kg·K",""),(box("T<sub>0</sub> = T + ${f('V²','2c<sub>p</sub>')} = 571.56 K"),""),(box("p<sub>0</sub> = p (${f('T<sub>0</sub>','T')})<sup>k/(k−1)</sup> = 3.441 × 10<sup>5</sup> Pa"),"")]),
  ('Incompressible','Now treat it as incompressible.',[("Density constant; without heat or friction the temperature does not change.",""),(box("T<sub>0</sub> = T = 550 K"),""),(box("p<sub>0</sub> = p + ${f('ρV²','2')} = 3.419 × 10<sup>5</sup> Pa"),""),("m and M are unchanged: 30.12 kg/s, 0.448","")])],
 "win(0,10,-3,3);frame();ln2(0,2,10,2,wire,5);ln2(0,-2,10,-2,wire,5);ln2(8,-0.8,8,0.8,ink,10);for(let i=0;i<5;i++){const x=(i*1.6+k*4)%8;pt(x,(i-2)*0.3,x>6.5?red:good,false,'')}tx('flow stops at the nose: stagnation',14,28,ink,14);")

exec(s1[s1.index('tail=src['):s1.index('# Q2(b) is the same')])

# Q6(a) repeats Oct 2024 Q6(a): tag it and show its card there
raw=open('assets/catalog.js',encoding='utf-8').read(); i=raw.index('window.AMIE = ')+14
C,n=json.JSONDecoder().raw_decode(raw[i:])
l=next(l for l in C['bfm']['lessons'] if l['folder']=='bf24-dimensional-benefits')
if ['apr2024','Q6(a)',4] not in l['qs']: l['qs'].append(['apr2024','Q6(a)',4])
open('assets/catalog.js','w',encoding='utf-8',newline='').write(raw[:i]+json.dumps(C)+raw[i+n:])
p='lessons/bfm/bf24-dimensional-benefits/lesson.html'; t=open(p,encoding='utf-8',newline='').read()
if 'AMIE Apr 2024 Q. No. 6(a)' not in t:
    card='<div class="card exq" style="margin:12px 0"><span class="tag">Also asked - AMIE Apr 2024 Q. No. 6(a) - 4 marks</span>%s</div>'%Q['Q6(a)'][1]
    assert '<!--/examq-->' in t
    open(p,'w',encoding='utf-8',newline='').write(t.replace('<!--/examq-->','<!--/examq-->\n'+card,1))
