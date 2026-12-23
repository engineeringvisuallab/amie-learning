# BFM Oct 2022, batch 1: Q1(b)(c), Q2(b), Q3(a)(b) + tags for repeated questions. Run from repo root.
s1=open('tools/build_bfm_apr2024_b1.py',encoding='utf-8').read()
exec(s1[:s1.index('# rheological diagram')].replace("['apr2024']","['oct2022']"))

add('bfz22-plunger-force','Q1(b)','Q2(b)','Force to move a plunger through an oil film',
 'The thin oil film is sheared by the moving plunger.','Pistons and hydraulic rams work against this drag.',
 [('Data','Write the data.',[("<u>Given:</u> cylinder 12.8 cm, plunger 12.6 cm, length 8 cm, V = 6 m/s, μ = 0.01 N·s/m²",""),("film thickness y = ${f('12.8 − 12.6','2')} = 0.1 cm = 0.001 m","Half of the difference of diameters.")]),
  ('Shear','Newton law of viscosity with a linear profile.',[("τ = μ ${f('V','y')} = 0.01 × ${f('6','0.001')} = 60 N/m²","")]),
  ('Force','Multiply by the wetted area.',[("A = π × 0.126 × 0.08 = 0.03167 m²",""),(box("F = τA = 1.90 N"),"")])],
 "win(0,10,0,6);frame();ln2(0,5,10,5,wire,5);ln2(0,1,10,1,wire,5);const x=6-(k%3);ln2(x,1.3,x+2,1.3,good,4);ln2(x,4.7,x+2,4.7,good,4);ln2(x,1.3,x,4.7,good,4);ln2(x+2,1.3,x+2,4.7,good,4);ln2(x+2,3,10,3,ink,5);pt(x,3,red,false,'V');")
add('bfz22-tank-manometer','Q1(c)','Q2(b)','Level of the gage liquid at A',
 'Both tanks push on the same gage liquid.','Tank levels are checked with such manometers.',
 [('Data','Change the air pressures into metres of water.',[("left air = −0.23 × 13.6 = −3.128 m",""),("right air = 0.21 kg/cm² = 2.1 m","1 kg/cm² is 10 m of water.")]),
  ('Left','Go down the oil from 15 m to 10 m.',[("h at 10 m = −3.128 + 0.8 × (15 − 10) = 0.872 m","")]),
  ('Balance','Reach level z at A from both sides.',[("0.872 + 1.5 (10 − z) = 2.1 + (12 − z)","Water stands from 12 m down to A.")]),
  ('Result','Solve for z.',[("15.872 − 1.5z = 14.1 − z",""),(box("elevation of A = 3.54 m"),"")])],
 "win(0,10,0,16);frame();ln2(1,15,4,15,wire,3);ln2(6,12,9,12,wire,3);ln2(2,15,2,10,wire,8);ln2(2,10,2,2,ink,8);ln2(2,2,8,2,ink,8);ln2(8,2,8,3.54,ink,8);ln2(8,3.54,8,12,wire,8);pt(2,10,ink,false,'10 m');pt(8,3.54,red,false,'A');pt(2,15-13*((k/4)%1),red,false,'');")
add('bfz22-pump-manometer','Q2(b)','Q2(a)','Flow rate through a 6 kW pump',
 'The manometer measures the rise from static pressure to total pressure.','Pumps are tested on site in this way.',
 [('Manometer','The tube at 2 faces the flow, so it reads stagnation pressure.',[("<u>Assumed:</u> point 2 is a total head tube, as drawn; 1 is a wall tapping; s of mercury = 13.6.",""),("${f('p<sub>02</sub> − p<sub>1</sub>','γ')} = 1.2 × (13.6 − 1) = 15.12 m","")]),
  ('Energy','Pump head is the rise of total head.',[("h<sub>p</sub> = 15.12 − ${f('V<sub>1</sub>²','2g')}",""),("Q = ${f('π','4')} (0.2)² V<sub>1</sub> = 0.031416 V<sub>1</sub>","")]),
  ('Power','Use P = γQh.',[("6000 = 9810 × Q × h<sub>p</sub> ⇒ h<sub>p</sub> = ${f('19.47','V<sub>1</sub>')}",""),("V<sub>1</sub>³ − 296.65 V<sub>1</sub> + 381.97 = 0","")]),
  ('Result','Take the practical root.',[("V<sub>1</sub> = 1.29 m/s","The other root, about 16.5 m/s, is too fast for a water pipe."),(box("Q = 0.0407 m³/s"),"")])],
 "win(0,10,-3,3);frame();ln2(0,1.5,4,1.5,wire,4);ln2(0,0,4,0,wire,4);ln2(6,1.3,10,1.3,wire,4);ln2(6,.2,10,.2,wire,4);ln2(2,0,2,-2,ink,6);ln2(2,-2,8,-2,ink,6);ln2(8,-2,8,.7,ink,6);pt(5,.75,good,false,'Pump');pt((k*2)%10,.75,red,false,'');")
add('bfz22-gate-depth','Q3(a)','Q4(a)','Water depth at which a hinged gate turns',
 'The gate turns when the centre of pressure rises above the hinge.','Automatic flood gates open like this.',
 [('Idea','Compare the centre of pressure with the hinge O.',[("O is 2 m above the bottom A; the top of the water is the top of the wetted gate.","")]),
  ('Centre','For a plane from the surface to the bottom.',[("depth of centre of pressure = ${f('2h','3')}",""),("its height above A = ${f('h','3')}","The 45° slope does not change the vertical position.")]),
  ('Turning','Clockwise when it is above O.',[("${f('h','3')} ≥ 2",""),(box("h = 6 m"),"For any depth above 6 m the gate turns.")])],
 "win(-1,9,-1,8);frame();ln2(-1,0,9,0,wire,4);ln2(0,0,7,7,ink,5);const h=4+2.8*(0.5+0.5*Math.sin(k));ln2(-1,h,h,h,good,2);pt(2,2,ink,false,'O');pt(h/3,h/3,red,false,'CP');")
add('bfz22-rotating-oil','Q3(b)','Q3(b)','Spinning oil container: spilling and exposed base',
 'The free surface becomes a paraboloid whose volume is half the cylinder around it.','Centrifuges and liquid seals use this shape.',
 [('Data','Write the data.',[("R = 0.2 m, H = 0.72 m, initial depth = 0.48 m",""),("paraboloid height z = ${f('ω²R²','2g')}","")]),
  ('Spilling','Wall rises as much as the centre falls.',[("z = 2 (0.72 − 0.48) = 0.48 m",""),(box("(i) ω = 15.34 rad/s"),"")]),
  ('Exposed','Vertex touches the base.',[("z = 0.72 m",""),(box("(ii) ω = 18.79 rad/s"),""),("oil left = ${f('1','2')} π (0.2)² (0.72) = 0.04524 m³",""),(box("spilled = 0.06032 − 0.04524 = 0.0151 m³"),"")]),
  ('Pressure','Head on the base at radius r.',[("h = 0.72 (${f('r','0.2')})²",""),(box("r = 0.1 m: p = 1.50 kPa"),""),(box("r = 0.2 m: p = 6.00 kPa"),"(iii)")])],
 "win(-.3,.3,-.1,.9);frame();ln2(-.2,0,.2,0,wire,4);ln2(-.2,0,-.2,.72,wire,4);ln2(.2,0,.2,.72,wire,4);const z=.48+.24*Math.sin(k);plot(r=>Math.max(0,.48-z/2+z*r*r/.04),good,3,false,-.2,.2);")

s2=open('tools/build_bfm_apr2023_b1.py',encoding='utf-8').read()
post=s1[s1.index('tail=src['):s1.index('# Q2(b) is the same')]
exec(post.replace('apr2024','oct2022').replace('Apr 2024','Oct 2022').replace('April 2024','October 2022'))

ALLQ=json.JSONDecoder().raw_decode(raw_q[raw_q.index('AMIEQ.bfm=')+10:])[0]
for folder,p,label,k in [('bfa24-rheology','oct2022','Oct 2022','Q1(a)'),('bfo23-bernoulli-newton','oct2022','Oct 2022','Q2(a)'),('bfa24-reynolds-transport','oct2022','Oct 2022','Q4(a)'),('pitot-static-tube','oct2022','Oct 2022','Q5(a)'),('triangular-notch','oct2022','Oct 2022','Q5(b)'),('bf24-dimensionless-numbers','apr2022','Apr 2022','Q6(a)')]:
    m=ALLQ[p][k][0]
    raw=open('assets/catalog.js',encoding='utf-8').read(); i=raw.index('window.AMIE = ')+14
    C,n=json.JSONDecoder().raw_decode(raw[i:])
    l=next(l for l in C['bfm']['lessons'] if l['folder']==folder)
    if [p,k,m] not in l['qs']: l['qs'].append([p,k,m])
    open('assets/catalog.js','w',encoding='utf-8',newline='').write(raw[:i]+json.dumps(C)+raw[i+n:])
    path='lessons/bfm/%s/lesson.html'%folder; t=open(path,encoding='utf-8',newline='').read()
    tag='AMIE %s Q. No. %s(%s)'%(label,k[1],k[3])
    if tag not in t:
        assert '<!--/examq-->' in t, folder
        card='<div class="card exq" style="margin:12px 0"><span class="tag">Also asked - %s - %d marks</span>%s</div>'%(tag,m,ALLQ[p][k][1])
        open(path,'w',encoding='utf-8',newline='').write(t.replace('<!--/examq-->','<!--/examq-->\n'+card,1))
