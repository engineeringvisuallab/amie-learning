# BFM Apr 2023, batch 1 (Q1-Q4). Reuses the helpers and page fixes of the Apr 2024 builder. Run from repo root.
s1=open('tools/build_bfm_apr2024_b1.py',encoding='utf-8').read()
exec(s1[:s1.index('# rheological diagram')].replace("['apr2024']","['apr2023']"))

add('bfs23-nozzle-manometer','Q1(a)','Q2(b)','Manometer reading below an oil nozzle',
 'Go from A down to the common level.','Pressure before a nozzle is often read with mercury.',
 [('Data','Write the data.',[("<u>Given:</u> s<sub>oil</sub> = 0.75, p<sub>A</sub> = 1.4 bar = 140 kPa, D is 0.8 m below A, h = D above B",""),("p<sub>A</sub>/γ<sub>w</sub> = ${f('140','9.81')} = 14.27 m of water","s of mercury = 13.6 assumed.")]),
  ('Balance','Equate pressures at level B C.',[("p<sub>B</sub> = p<sub>C</sub>",""),("14.27 + 0.75 (0.8 + h) = 13.6 h","D is open to the atmosphere.")]),
  ('Result','Solve for h.',[("14.87 = 12.85 h",""),(box("h = 1.157 m"),"")])],
 "win(0,10,-3,3);frame();ln2(0,2.5,5,2.5,wire,4);ln2(5,2.5,9,2,wire,4);ln2(0,1,5,1,wire,4);ln2(5,1,9,1.5,wire,4);ln2(3,1,3,-2,good,8);ln2(3,-2,5,-2,ink,8);ln2(5,-2,5,-0.5,ink,8);ln2(1,-2,7,-2,mute,2,true);ln2(1,-0.5,7,-0.5,mute,2,true);pt(2,1.75,ink,false,'A');pt(3,-2,ink,false,'B');pt(5,-0.5,ink,false,'D');pt((k*3)%9,1.75,red,false,'');")
add('bfs23-manometer-liquid-b','Q1(b)','Q2(b)','Specific gravity of liquid B with a negative gauge pressure',
 'A vacuum at A pulls the liquid B up.','Suction pressures in pumps are measured like this.',
 [('Data','Convert the pressure at A.',[("h<sub>A</sub> = ${f('−11','9.81')} = −1.121 m of water",""),("<u>Assumed:</u> liquid of s = 1.60 lies between A (3.2) and D (2.7); liquid B stands at 3.4 (left) and 3.0 (open limb).","Read from the printed figure; check with the paper.")]),
  ('Down','Go from A down to D.',[("h<sub>D</sub> = −1.121 + 1.6 (3.2 − 2.7) = −0.321 m","")]),
  ('Air','Air carries the same pressure up to G.',[("h<sub>G</sub> = h<sub>D</sub> = −0.321 m","")]),
  ('Liquid B','Balance liquid B.',[("h<sub>G</sub> + s<sub>B</sub> (3.4 − 3.0) = 0",""),(box("s<sub>B</sub> = ${f('0.321','0.4')} = 0.80"),"")])],
 "win(0,10,2.4,3.7);frame();ln2(2,3.2,3,3.2,wire,6);ln2(3,3.2,3,2.7,wire,10);ln2(3,2.7,4,2.7,ink,10);ln2(4,2.7,4,3.55,mute,2,true);ln2(4,3.55,6,3.55,mute,2,true);ln2(6,3.4,6,2.9,good,10);ln2(6,2.9,8,2.9,good,10);ln2(8,2.9,8,3.0,good,10);pt(2,3.2,ink,false,'A');pt(4,2.7,ink,false,'D');pt(6,3.4,ink,false,'G');pt(8,3.0,ink,false,'F');pt([2,4,6,8][Math.floor(k*1.5)%4],[3.2,2.7,3.4,3.0][Math.floor(k*1.5)%4],red,false,'');")
add('bfs23-atmosphere-pressure','Q1(c)','Q1(b)','Pressure at 7.6 km height: isothermal and adiabatic',
 'Pressure falls with height; the law depends on temperature.','Aircraft cabins are pressurised for this reason.',
 [('Data','Write the hydrostatic law.',[("p<sub>0</sub> = 101.3 kPa, T<sub>0</sub> = 288.15 K, z = 7600 m, R = 287, k = 1.4",""),("dp = −ρg dz",""),("${f('gz','RT<sub>0</sub>')} = ${f('9.81 × 7600','287 × 288.15')} = 0.9015","")]),
  ('Isothermal','Constant temperature.',[("ρ = ${f('p','RT<sub>0</sub>')} ⇒ p = p<sub>0</sub> e<sup>−gz/RT<sub>0</sub></sup>",""),(box("p = 101.3 × e<sup>−0.9015</sup> = 41.12 kPa"),"")]),
  ('Adiabatic','Now the adiabatic law.',[("${f('p','ρ<sup>k</sup>')} = constant ⇒ p = p<sub>0</sub> [1 − ${f('k − 1','k')} ${f('gz','RT<sub>0</sub>')}]<sup>k/(k−1)</sup>",""),(box("p = 101.3 × (0.7424)<sup>3.5</sup> = 35.72 kPa"),"")])],
 "win(0,10,0,110);frame();plot(z=>101.3*Math.exp(-z*0.1186),wire,4,false,0,10);plot(z=>101.3*Math.pow(1-0.0339*z,3.5),good,4,false,0,10);const z=3.8+3.8*Math.sin(k);pt(z,101.3*Math.exp(-z*0.1186),red,false,'');tx('orange isothermal, green adiabatic (z in km)',14,28,ink,12);")
add('bfs23-triangular-gate','Q2(b)','Q4(a)','Triangular gate held by a counterweight',
 'Water moment about the pivot equals weight moment.','Automatic tide gates use a counterweight.',
 [('Data','Read the gate.',[("<u>Given:</u> pivot 180 mm below water; gate top 210 mm below pivot; height 0.45 m; base 0.30 + 0.60 = 0.90 m; apex at top",""),("A = ½ × 0.9 × 0.45 = 0.2025 m², &nbsp; h̄ = 0.39 + 0.30 = 0.69 m","")]),
  ('Force','Find the force and centre of pressure.',[("F = 9810 × 0.69 × 0.2025 = 1370.7 N",""),("h<sub>p</sub> = h̄ + ${f('bH³/36','A h̄')} = 0.69 + 0.0163 = 0.7063 m","")]),
  ('Moment','Take moments about the pivot.',[("W × L = 1370.7 × (0.7063 − 0.18)",""),(box("W × L = 721.4 N·m"),"")]),
  ('Pointer','Locate the point where the force acts.',[("It lies on the median from the apex, 0.316 m below the apex.",""),("x = 0.30 + (0.45 − 0.30) × ${f('0.316','0.45')} = 0.405 m",""),(box("Pointer: 0.134 m above the base, 0.405 m from the left corner"),"")])],
 "win(-0.3,1.2,-0.15,0.95);frame();ln2(0,0,0.9,0,wire,4);ln2(0,0,0.3,0.45,wire,4);ln2(0.3,0.45,0.9,0,wire,4);ln2(0.3,0.45,0.45,0,mute,2,true);ln2(-0.25,0.84,1.1,0.84,good,2);pt(0.405,0.134,red,false,'P');pt(0.4,0.15,ink,false,'G');ln2(0.405+0.3+0.03*Math.sin(k*3),0.134,0.43,0.134,red,3);")
add('bfs23-floating-log','Q3(b)','Q4(a)','Depth of immersion of a floating wooden log',
 'Weight equals the weight of water displaced.','Timber is moved by floating it on rivers.',
 [('Law','Use the law of floatation.',[("D = 2 m, L = 5 m, s = 0.425, r = 1 m",""),("Submerged segment area = s × πr² = 0.425π = 1.335 m²","The length cancels.")]),
  ('Segment','Write the segment area.',[("A = r² (θ − ${f('sin 2θ','2')}) = 1.335","θ = half angle of the wetted arc.")]),
  ('Solve','Solve by trial.',[("θ = 1.452 rad = 83.2°","")]),
  ('Depth','Find the depth.',[(box("d = r (1 − cos θ) = 0.882 m"),"")])],
 "win(-2,2,-2,2);frame();const y=0.118+0.04*Math.sin(k*2);for(let i=0;i<60;i++){const a=i*Math.PI/30,b=a+Math.PI/30;ln2(Math.cos(a),y+Math.sin(a),Math.cos(b),y+Math.sin(b),wire,4)}ln2(-2,0,2,0,good,3);ln2(0,y-1,0,0,red,3);pt(0,y,ink,false,'O');tx('depth 0.882 m',14,28,ink,14);")
add('bfs23-jet-moving-plate','Q4(b)','Q4(b)','Power from a jet striking a moving inclined plate',
 'Only the relative velocity normal to the plate counts.','Impulse turbines work on this principle.',
 [('Data','Write the data.',[("d = 55 mm, a = 0.002376 m², V = 30 m/s, u = 18 m/s, θ = 40°","")]),
  ('Force','Force normal to the plate.',[("F<sub>n</sub> = ρa (V − u)² sin θ = 1000 × 0.002376 × 144 × 0.6428",""),(box("F<sub>n</sub> = 219.9 N"),"Single moving plate.")]),
  ('Power','Component along the motion does work.',[("F<sub>x</sub> = F<sub>n</sub> sin θ = 141.3 N",""),(box("Power = F<sub>x</sub> u = 2544 W = 2.54 kW"),"")]),
  ('Efficiency','Divide by the jet power.',[("Input = ½ ρaV³ = 32 074 W",""),(box("η = ${f('2544','32074')} = 7.93 %"),"")])],
 "win(0,10,-3,3);frame();const x=4+1.5*((k*0.8)%1);ln2(x-1.3,-1.1,x+1.3,1.1,wire,8);ln2(0,0,x,0,good,6);ln2(x,0,x+1.3,-1.55,red,3);for(let i=0;i<5;i++){const s=(i*1.2+k*7)%6;if(s<x)pt(s,0,good,false,'')}pt(x,0,ink,false,'');")

post=s1[s1.index('tail=src['):s1.index('# Q2(b) is the same')]
for a,b in [('apr2024','apr2023'),('Apr 2024','Apr 2023'),('April 2024','April 2023')]:
    post=post.replace(a,b)
exec(post)

# repeated questions: tag the old lesson and show the new card there
for folder,k in [('bfo23-inclined-surface','Q2(a)'),('bf24-metacentre','Q3(a)'),('rotating-fluid-paraboloid','Q4(a)')]:
    raw=open('assets/catalog.js',encoding='utf-8').read(); i=raw.index('window.AMIE = ')+14
    C,n=json.JSONDecoder().raw_decode(raw[i:])
    l=next(l for l in C['bfm']['lessons'] if l['folder']==folder)
    if ['apr2023',k,Q[k][0]] not in l['qs']: l['qs'].append(['apr2023',k,Q[k][0]])
    open('assets/catalog.js','w',encoding='utf-8',newline='').write(raw[:i]+json.dumps(C)+raw[i+n:])
    p='lessons/bfm/%s/lesson.html'%folder; t=open(p,encoding='utf-8',newline='').read()
    tag='AMIE Apr 2023 Q. No. %s(%s)'%(k[1],k[3])
    if tag not in t:
        card='<div class="card exq" style="margin:12px 0"><span class="tag">Also asked - %s - %d marks</span>%s</div>'%(tag,Q[k][0],Q[k][1])
        assert '<!--/examq-->' in t, folder
        open(p,'w',encoding='utf-8',newline='').write(t.replace('<!--/examq-->','<!--/examq-->\n'+card,1))
