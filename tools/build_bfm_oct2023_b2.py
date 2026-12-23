# BFM Oct 2023, batch 2 (Q5-Q7). Reuses the helpers and page fixes of the Apr 2024 builder. Run from repo root.
s1=open('tools/build_bfm_apr2024_b1.py',encoding='utf-8').read()
exec(s1[:s1.index('# rheological diagram')].replace("['apr2024']","['oct2023']"))

add('bfo23-system-control-volume','Q5(a)','Q1(b)','Control volume approach and system approach',
 'Watch the fluid, or watch a fixed window.','Pumps, turbines and nozzles are analysed with a control volume.',
 [('Why','Why is the control volume preferred?',[("A <b>system</b> is a fixed mass; a <b>control volume</b> (CV) is a fixed region in space.",""),("Fluid particles move and deform, so following one mass is difficult. Engineers need forces and flow at a fixed device, so the CV approach is preferred.","")]),
  ('Compare','Relate the two for a property B.',[("Let B be an extensive property and b = ${f('dB','dm')}.",""),("At t the system fills the CV. At t + Δt some mass has left and new mass has entered.",""),("${f('dB<sub>sys</sub>','dt')} = ${f('∂B<sub>CV</sub>','∂t')} + Ḃ<sub>out</sub> − Ḃ<sub>in</sub>","")]),
  ('Theorem','Write the Reynolds transport theorem.',[(box("${f('dB<sub>sys</sub>','dt')} = ${f('∂','∂t')} ∫<sub>CV</sub> ρb dV + ∮<sub>CS</sub> ρb (V·n) dA"),"")]),
  ('Terms','Explain the terms.',[("Left side: rate of change of B of the system.",""),("First term: rate of change of B stored in the CV (zero for steady flow).",""),("Second term: net outflow of B through the control surface; n is the outward normal, V the velocity relative to the surface.",""),("b = 1, V, e give the continuity, momentum and energy equations.","")])],
 "win(0,10,0,10);frame();const R=(x,col,w)=>{ln2(x,3,x+4,3,col,w);ln2(x+4,3,x+4,7,col,w);ln2(x+4,7,x,7,col,w);ln2(x,7,x,3,col,w)};R(2,wire,5);R(2+1.8*(k%1),red,3);tx('orange: control volume, red: system',14,28,ink,14);")
add('bfo23-pipe-flow-rate','Q6(b)','Q5(b)','Flow rate through a pipe with two elbows and a globe valve',
 'The head is used up by friction, fittings and exit velocity.','House and plant pipelines are checked this way.',
 [('Data','Write the data.',[("<u>Given:</u> D = 0.11 m, L = 150 m, K<sub>ent</sub> = 0.5, two elbows 2 × 0.9, globe valve 10, μ = 1.02 × 10<sup>−3</sup>",""),("<u>Assumed:</u> from the figure, net head = 25 − 13 = 12 m; free discharge; ε = 0.046 mm, ρ = 1000 kg/m³.","")]),
  ('Energy','Apply the energy equation.',[("12 = ${f('V²','2g')} (1 + 0.5 + 1.8 + 10 + f ${f('150','0.11')})",""),("12 = ${f('V²','2g')} (13.3 + 1363.6 f)","The 1 is the exit velocity head.")]),
  ('Trial','Guess f and check it.',[("ε/D = 0.00042; try f = 0.018 ⇒ V = 2.49 m/s",""),("Re = ${f('1000 × 2.49 × 0.11','1.02 × 10<sup>−3</sup>')} = 2.69 × 10<sup>5</sup> ⇒ f = 0.0179 (agrees), V = 2.50 m/s","")]),
  ('Result','Find the discharge.',[(box("Q = ${f('π × 0.11²','4')} × 2.50 = 0.0238 m³/s = 23.8 L/s"),"")])],
 "win(0,10,-2,28);frame();ln2(0,25,3,25,good,3);ln2(3,0,3,27,wire,3);ln2(3,0,6,0,wire,8);ln2(6,0,6,13,wire,8);ln2(6,13,10,13,wire,8);pt(8,13,red,false,'valve');const s=(k*6)%20;pt(s<3?3+s:s<16?6:6+s-16,s<3?0:s<16?s-3:13,good,false,'');")
add('bfo23-trapezoidal-best','Q7(a)','Q7(a)','Most economical trapezoidal channel',
 'Smallest wetted perimeter gives the largest flow.','Irrigation canals are built with this shape.',
 [('Meaning','Define the most economical section.',[("<u>Most economical section:</u> for a given area, slope and roughness it carries the maximum discharge; so the wetted perimeter is minimum.","")]),
  ('Geometry','Write area and perimeter.',[("Bed width b, depth d, side slope n horizontal : 1 vertical",""),("A = (b + nd) d, &nbsp; P = b + 2d √(1 + n²)",""),("b = ${f('A','d')} − nd ⇒ P = ${f('A','d')} − nd + 2d √(1 + n²)","")]),
  ('Depth','Differentiate with respect to depth.',[("${f('dP','dd')} = −${f('A','d²')} − n + 2√(1 + n²) = 0",""),(box("${f('b + 2nd','2')} = d √(1 + n²)"),"Half the top width equals one sloping side.")]),
  ('Radius','Find the hydraulic mean depth.',[(box("m = ${f('A','P')} = ${f('d','2')}"),"")]),
  ('Slope','Best side slope.',[("With A and d fixed by the above, ${f('dP','dn')} = 0 gives n = ${f('1','√3')}",""),(box("Sides at 60° to the horizontal: half of a regular hexagon (Proved)"),"")])],
 "win(-5,5,-1,4);frame();const n=0.577+0.45*Math.sin(k),d=2,b=2*d*(Math.sqrt(1+n*n)-n);ln2(-b/2,0,b/2,0,wire,5);ln2(b/2,0,b/2+n*d,d,wire,5);ln2(-b/2,0,-b/2-n*d,d,wire,5);ln2(-b/2-n*d,d,b/2+n*d,d,good,3);ln2(0,0,0,d,mute,2,true);tx('side slope n = '+n.toFixed(2),14,28,ink,14);")

add('bfo23-pump-pi','Q6(a)','Q6(c)','Buckingham pi theorem for a centrifugal pump',
 'Six variables become three groups.','Pump performance curves are drawn with these groups.',
 [('Count','Count variables and dimensions.',[("Q = f(ρ, N, D, P, μ); n = 6",""),("Q [L³T<sup>−1</sup>], ρ [ML<sup>−3</sup>], N [T<sup>−1</sup>], D [L], P [ML<sup>−1</sup>T<sup>−2</sup>], μ [ML<sup>−1</sup>T<sup>−1</sup>]; m = 3",""),("π terms = 6 − 3 = 3; repeating variables ρ, N, D","")]),
  ('Flow group','First group with discharge.',[("π<sub>1</sub> = ρ<sup>a</sup> N<sup>b</sup> D<sup>c</sup> Q: M: a = 0; T: −b − 1 = 0; L: −3a + c + 3 = 0",""),("π<sub>1</sub> = ${f('Q','ND³')}","")]),
  ('Pressure group','Second group with pressure.',[("M: a + 1 = 0; T: −b − 2 = 0; L: −3a + c − 1 = 0",""),("π<sub>2</sub> = ${f('P','ρN²D²')}","")]),
  ('Viscous group','Third group with viscosity.',[("M: a + 1 = 0; T: −b − 1 = 0; L: −3a + c − 1 = 0",""),("π<sub>3</sub> = ${f('μ','ρND²')}","The inverse of a Reynolds number.")]),
  ('Relation','Write the relationship.',[(box("Q = ND³ φ(${f('P','ρN²D²')}, ${f('μ','ρND²')})"),"")])],
 "win(0,10,0,10);frame();['Q','ρ','N','D','P','μ'].forEach((s,i)=>pt(1+((i%2)*1.2),8.5-i*1.4,wire,false,s));ln2(4,5,6,5,mute,3);[['π1',7.5],['π2',5],['π3',2.5]].forEach((q,i)=>pt(8+0.4*Math.sin(k*2+i),q[1],red,false,q[0]));")

post=s1[s1.index('tail=src['):s1.index('# Q2(b) is the same')]
for a,b in [('apr2024','oct2023'),('Apr 2024','Oct 2023'),('April 2024','October 2023'),('Basic Fluid Mechanics April','Basic Fluid Mechanics October')]:
    post=post.replace(a,b)
exec(post)

# repeated questions: tag the old lesson and show the new card there
for folder,k in [('pitot-static-tube','Q5(b)'),('orifice-coefficient','Q5(c)'),('bf24-cd-nozzle','Q7(b)')]:
    raw=open('assets/catalog.js',encoding='utf-8').read(); i=raw.index('window.AMIE = ')+14
    C,n=json.JSONDecoder().raw_decode(raw[i:])
    l=next(l for l in C['bfm']['lessons'] if l['folder']==folder)
    if ['oct2023',k,Q[k][0]] not in l['qs']: l['qs'].append(['oct2023',k,Q[k][0]])
    open('assets/catalog.js','w',encoding='utf-8',newline='').write(raw[:i]+json.dumps(C)+raw[i+n:])
    p='lessons/bfm/%s/lesson.html'%folder; t=open(p,encoding='utf-8',newline='').read()
    tag='AMIE Oct 2023 Q. No. %s(%s)'%(k[1],k[3])
    if tag not in t:
        card='<div class="card exq" style="margin:12px 0"><span class="tag">Also asked - %s - %d marks</span>%s</div>'%(tag,Q[k][0],Q[k][1])
        assert '<!--/examq-->' in t, folder
        open(p,'w',encoding='utf-8',newline='').write(t.replace('<!--/examq-->','<!--/examq-->\n'+card,1))
