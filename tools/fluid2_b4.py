from fluid2_common import lesson, P

# ============================================================ Q6(a)  pitot-static tube
lesson(folder='pitot-static-tube', tag='AMIE 2026 Q6(a)', marks=3, topic='Flow measurement',
 title='Pitot-static tube: sketch and working principle: voice lesson with BUET-pattern answer',
 meta='Interactive 2D lesson: draw a pitot-static tube and explain its working: the stagnation pressure at the nose minus the static pressure gives the dynamic pressure and hence the velocity, v = sqrt(2 g h (S_m/S - 1)). Based on AMIE Basic Fluid Mechanics 2026 Q6(a).',
 h1='Measure the speed of water with one bent tube',
 real="an <b>aircraft speed indicator</b>, a wind-tunnel probe, or a probe in a water main. The tube is held into the flow and the manometer reading gives the speed at that point without any moving parts.",
 hint="Water flows from the left. The nose faces the flow; the side holes feel only the ordinary pressure. The U-tube shows the difference as a height h.",
 aria='A pitot-static tube in a pipe facing the flow, with its nose and side holes connected to a mercury U-tube manometer',
 card='Pitot-static tube: nose pressure, side pressure, manometer',
 data=r'''const G=9.81,SM=13.6,HMAX=.08;
const n=(x,d)=>x.toFixed(d);
const HX=()=>HMAX*(.65+.35*Math.sin(performance.now()/1000*.8));
const VEL=h=>Math.sqrt(2*G*h*(SM-1)),VEX=VEL(HMAX);
const PY=140,NX=250,KP=750;
const SOL=[
["<div class='ttl'>Ans. to the Q. No. 6(a)</div>","<u>To do:</u> draw a pitot-static tube and explain its working principle."],
["<u>Sketch:</u> The instrument is two concentric tubes (see the figure). The inner tube is open at the nose, which faces the flow, and measures the <b>stagnation pressure</b> p<sub>0</sub>. The outer tube is closed at the nose and has small holes on the sides, parallel to the flow, which measure the <b>static pressure</b> p. Both are connected to the two limbs of a differential U-tube manometer."],
["<u>Working principle:</u> At the nose, point 2, the fluid is brought to rest (stagnation point, v<sub>2</sub> = 0). Far from the tube, point 1, the speed is v and the pressure is p. Bernoulli's equation along the streamline from 1 to 2 (same level):",eq(f("p","&gamma;")+" + "+f("v&sup2;","2g")+" = "+f("p<sub>0</sub>","&gamma;"),1),eq("p<sub>0</sub> &minus; p = &frac12; &rho; v&sup2;",2),"The pressure difference is the <b>dynamic pressure</b>, &frac12; &rho; v&sup2;. The side holes, where the stream just glides past, record only the static pressure p."],
["<u>Manometer reading:</u> let the manometer liquid have specific gravity S<sub>m</sub> and the flowing liquid S, with level difference h. Then",eq(f("p<sub>0</sub> &minus; p","&gamma;")+" = h"+"("+f("S<sub>m</sub>","S")+" &minus; 1)",3),"From (2) and (3),",eq(f("v&sup2;","2g")+" = h"+"("+f("S<sub>m</sub>","S")+" &minus; 1)",4)],
["<u>Velocity:</u>",eq("v = &radic;[ 2 g h ("+f("S<sub>m</sub>","S")+" &minus; 1) ]",5),"In practice a coefficient C<sub>v</sub> (about 0.98 to 1.0) corrects for the shape of the tube: v<sub>actual</sub> = C<sub>v</sub> v.","<div class='box'><b>Ans.</b> &nbsp; v = &radic;[2gh(S<sub>m</sub>/S &minus; 1)]</div>"],
["<u>Example</u> (not asked): water, mercury (S<sub>m</sub> = 13.6), h = "+(HMAX*1000).toFixed(0)+" mm: v = &radic;(2 &times; 9.81 &times; "+HMAX+" &times; 12.6) = "+n(VEX,2)+" m/s.",TH+" one reading of the manometer gives the local speed in the flow."]];
const N=[
"Welcome. How can we measure the speed of flowing water without any moving parts? The answer is the pitot-static tube. Look at the picture: water flows from the left, a thin tube is held in the stream with its nose facing the flow, and the two ends of the tube go to a U-shaped manometer filled with mercury. The height difference h is the clue to the speed.",
"Step one. The sketch. The instrument is really two tubes, one inside the other. The inner tube has an open nose, pointing directly at the flow. The outer tube is closed at the nose, but has small holes along its sides, parallel to the flow. The red tube and the blue tube lead to the two limbs of the U-tube.",
"Step two. The principle. At the nose, the flowing water hits the opening and is brought to rest. This is called the stagnation point, and its pressure, p zero, is bigger than the ordinary pressure, because the motion energy is changed into pressure. Bernoulli's equation from far upstream to the nose gives p over gamma plus v squared over two g equals p zero over gamma. So p zero minus p equals half rho v squared, the dynamic pressure. The side holes, over which water just glides, feel only the ordinary static pressure p.",
"Step three. The manometer. The red limb feels p zero, the blue limb feels p. The bigger pressure pushes the mercury down on the red side. The difference in mercury levels is h. The pressure difference, in metres of flowing liquid, is h times, the specific gravity of mercury over the specific gravity of the liquid, minus one. This must equal v squared over two g.",
"Step four. Solve for v. The speed equals the square root of two g h times, S m over S, minus one. For water and mercury, S m over S is thirteen point six. For example, with h of eighty millimetres, v is the square root of two times nine point eight one times zero point zero eight times twelve point six, which is "+n(VEX,2)+" metres per second. A real tube needs a small correction coefficient, close to one.",
"To finish: the speed of flow at a point equals the square root of two g h, S m over S minus one. As the speed rises, the mercury difference h also rises, as the moving U-tube shows."];
const T=["Welcome: measuring speed","Part 1: the sketch","Part 2: the principle","Part 3: the manometer","Part 4: the velocity","Conclusion"];''',
 draw=r'''const h=HX(),hp=h*KP,xs=330;
c.strokeStyle=ink;c.lineWidth=4;c.beginPath();c.moveTo(20,60);c.lineTo(500,60);c.moveTo(20,220);c.lineTo(500,220);c.stroke();
c.globalAlpha=.18;c.fillStyle=wl;c.fillRect(20,60,480,160);c.globalAlpha=1;
for(let i=0;i<22;i++){const u=((t*45+i*61)%480),y=72+((i*29)%140);if(Math.abs(y-PY)<12&&u>NX-20&&u<NX+80)continue;const yy=Math.abs(y-PY)<24&&u>NX-30&&u<NX+80?y+(y>PY?8:-8):y;c.fillStyle=wl;c.beginPath();c.arc(20+u,yy,2.5,0,7);c.fill()}
Tx('flow  \u2192',30,50,wl,13,true);
Poly([[NX-14,PY-9],[NX,PY-14],[xs,PY-14],[xs,40],[xs+12,40],[xs+12,PY+14],[NX,PY+14],[NX-14,PY+9]].slice(0,8),'rgba(0,0,0,0.06)',ink,3);
Poly([[NX-14,PY-3],[xs+6,PY-3],[xs+6,40],[xs+6,40]],null,null);
Ln(NX-16,PY,xs+3,PY,red,6);Ln(xs+3,PY,xs+3,32,red,6);
Ln(NX+36,PY-12,NX+36,PY-24,good,1);Dt(NX+40,PY-14,good);Dt(NX+40,PY+14,good);Tx('static holes',NX+14,PY-30,good,12,true);Tx('nose: stagnation point',NX-70,PY+36,red,12,true);
Ln(xs+3,32,450,32,red,4);Ln(450,32,450,300,red,4);
Ln(xs+11,48,xs+11,40,wl,4);Ln(xs+11,40,486,40,'#3b6fd0',4);Ln(486,40,486,300,'#3b6fd0',4);
const yl=360+hp/2,yr=360-hp/2;c.fillStyle='rgba(150,150,170,.8)';c.fillRect(444,yl,12,420-yl);c.fillRect(480,yr,12,420-yr);c.fillRect(444,410,48,10);
c.strokeStyle=ink;c.lineWidth=3;c.strokeRect(444,300,12,120);c.strokeRect(480,300,12,120);
Dm(520,yr,yl,red);Tx('h',506,(yl+yr)/2+4,red,13,true);Tx('mercury',404,438,mute,12,true);Tx('p0',432,292,red,12,true);Tx('p',496,292,'#3b6fd0',12,true);
if(st>=2){Dt(NX-14,PY,red);Tx('p0 = p + \u00bd\u03c1v\u00b2',NX-120,PY-34,red,13,true)}
if(st>=3){Tx('p0 \u2212 p = \u03b3 h (S_m/S \u2212 1)',24,330,ink,13,true)}
if(st>=4){Tx('v = \u221a[2gh(S_m/S \u2212 1)]',24,360,good,15,true);Tx('h = '+(h*1000).toFixed(0)+' mm  \u2192  v = '+VEL(h).toFixed(2)+' m/s',24,388,good,13,true)}
Cap(['','two tubes: open nose + side holes','stagnation pressure minus static pressure = \u00bd\u03c1v\u00b2','the manometer turns pressure into a height h','faster flow, bigger h','v from one manometer reading'][st]);
''')
P['pitot-static-tube'] = r'''
const h=HX(),hp=h*KP;
return [
[[0,[100,140],"water flows past"],[.35,[NX-14,PY],"the nose faces the flow"],[.75,[468,360],"the manometer shows h"]],
[[0,[NX-14,PY],"inner tube: open nose"],[.4,[NX+40,PY-14],"side holes: static pressure"],[.8,[450,200],"two tubes to the manometer"]],
[[0,[NX-14,PY],"stagnation point: speed is zero"],[.5,[NX-30,PY-34],"p0 = p + \u00bd\u03c1v\u00b2"],[.85,[NX+40,PY-14],"the sides feel only p"]],
[[0,[450,330],"high pressure p0: mercury goes down"],[.4,[486,330],"low pressure p: mercury goes up"],[.8,[512,360],"the difference is h"]],
[[0,[150,360],"v from h"],[.6,[150,388],"example: 80 mm gives 4.45 m/s"]],
[[0,[150,360],"one reading gives the speed"]]][st]'''

# ============================================================ Q6(c)  dimensional analysis
lesson(folder='dimensional-pump', tag='AMIE 2026 Q6(c)', marks=10, topic='Dimensional analysis',
 title="Buckingham pi theorem for an axial flow pump: voice lesson with BUET-pattern solution",
 meta="Interactive 2D lesson: advantages of dimensional analysis, then find the dimensionless groups for the power of an axial flow pump P = f(rho, N, D, delta H, Q) by Buckingham's pi method with repeating variables rho, N, D. Based on AMIE Basic Fluid Mechanics 2026 Q6(c).",
 h1="Six variables, three groups: how to test a pump with a small model",
 real="a <b>pump manufacturer</b> who tests a small model in the laboratory and predicts the big pump. Dimensionless groups say how to scale the speed, flow and power from the model to the real machine without testing every size.",
 hint="The table lists the dimensions of every variable (mass M, length L, time T). Each step picks a variable and balances its exponents.",
 aria='An impeller and a table of dimensions of power, density, speed, diameter, head and flow rate, with three dimensionless groups',
 card='Dimensionless groups for an axial flow pump',
 data=r'''const VARS=[['P',1,2,-3],['\u03c1',1,-3,0],['N',0,0,-1],['D',0,1,0],['\u0394H',0,1,0],['Q',0,3,-1]];
const TX=[40,100,160,220,280,340],TY=330;
const SOL=[
["<div class='ttl'>Ans. to the Q. No. 6(c)</div>","<u>(a) Advantages of dimensional analysis:</u>","1. It reduces the number of variables of a problem, so fewer experiments are needed.","2. It checks the dimensional homogeneity of equations and gives the form of the relation between variables.","3. It allows results of a small <b>model</b> test to be applied to the <b>prototype</b> (similarity).","4. It combines the variables into dimensionless groups, independent of the system of units."],
["<u>(b) Dimensionless groups.</u> The power P depends on &rho;, N, D, &Delta;H and Q:",eq("P = f(&rho;, N, D, &Delta;H, Q)",1),"Number of variables n = 6, with dimensions [M L T]:","P = ML&sup2;T<sup>&minus;3</sup>, &nbsp; &rho; = ML<sup>&minus;3</sup>, &nbsp; N = T<sup>&minus;1</sup>, &nbsp; D = L, &nbsp; &Delta;H = L, &nbsp; Q = L&sup3;T<sup>&minus;1</sup>","Fundamental dimensions m = 3. By Buckingham's &pi; theorem, number of &pi; groups = n &minus; m = 6 &minus; 3 = 3."],
["<u>Repeating variables</u> (m = 3, containing M, L and T and not forming a dimensionless group): &rho;, N, D. Each &pi; group is one of the remaining variables times these:",eq("&pi;<sub>1</sub> = P &rho;<sup>a</sup> N<sup>b</sup> D<sup>c</sup>,  &pi;<sub>2</sub> = Q &rho;<sup>a</sup> N<sup>b</sup> D<sup>c</sup>,  &pi;<sub>3</sub> = &Delta;H &rho;<sup>a</sup> N<sup>b</sup> D<sup>c</sup>",2)],
["<u>&pi;<sub>1</sub></u> = P &rho;<sup>a</sup> N<sup>b</sup> D<sup>c</sup> = (ML&sup2;T<sup>&minus;3</sup>)(ML<sup>&minus;3</sup>)<sup>a</sup>(T<sup>&minus;1</sup>)<sup>b</sup>(L)<sup>c</sup> = M<sup>0</sup>L<sup>0</sup>T<sup>0</sup>","M: 1 + a = 0 &nbsp;&rArr;&nbsp; a = &minus;1","T: &minus;3 &minus; b = 0 &nbsp;&rArr;&nbsp; b = &minus;3","L: 2 &minus; 3a + c = 0 &nbsp;&rArr;&nbsp; c = &minus;5",eq("&pi;<sub>1</sub> = "+f("P","&rho; N&sup3; D<sup>5</sup>")+"  (power coefficient)",3)],
["<u>&pi;<sub>2</sub></u> = Q &rho;<sup>a</sup> N<sup>b</sup> D<sup>c</sup> = (L&sup3;T<sup>&minus;1</sup>)(ML<sup>&minus;3</sup>)<sup>a</sup>(T<sup>&minus;1</sup>)<sup>b</sup>(L)<sup>c</sup>","M: a = 0 &nbsp;&nbsp; T: &minus;1 &minus; b = 0 &Rightarrow; b = &minus;1 &nbsp;&nbsp; L: 3 + c = 0 &Rightarrow; c = &minus;3",eq("&pi;<sub>2</sub> = "+f("Q","N D&sup3;")+"  (flow coefficient)",4)],
["<u>&pi;<sub>3</sub></u> = &Delta;H &rho;<sup>a</sup> N<sup>b</sup> D<sup>c</sup> = (L)(ML<sup>&minus;3</sup>)<sup>a</sup>(T<sup>&minus;1</sup>)<sup>b</sup>(L)<sup>c</sup>","M: a = 0 &nbsp;&nbsp; T: b = 0 &nbsp;&nbsp; L: 1 + c = 0 &Rightarrow; c = &minus;1",eq("&pi;<sub>3</sub> = "+f("&Delta;H","D"),5),"(If the head is expressed as energy per unit mass, g&Delta;H, with dimensions L&sup2;T<sup>&minus;2</sup>, the same method gives the head coefficient g&Delta;H/N&sup2;D&sup2;.)"],
["<u>Result:</u> any dimensionless group can be written as a function of the others,",eq(f("P","&rho; N&sup3; D<sup>5</sup>")+" = &phi;"+"( "+f("Q","N D&sup3;")+" ,  "+f("&Delta;H","D")+" )",6),"<div class='box'><b>Ans.</b> &nbsp; &pi;<sub>1</sub> = P/(&rho;N&sup3;D<sup>5</sup>), &nbsp; &pi;<sub>2</sub> = Q/(ND&sup3;), &nbsp; &pi;<sub>3</sub> = &Delta;H/D</div>",TH+" a model and its prototype behave alike if their &pi;<sub>2</sub> and &pi;<sub>3</sub> are equal; then &pi;<sub>1</sub> is equal too, and the power of the large pump follows."]];
const N=[
"Welcome. Suppose we want to know how much power P an axial flow pump needs. The power depends on the fluid density, the speed of rotation, the rotor diameter, the head, and the flow rate. That is five variables, which is too many to test one by one. Dimensional analysis combines them into a smaller set of numbers without units. First, why is this method useful? It reduces the number of variables and experiments. It checks equations. It gives the form of the relation. And it lets us predict the large pump from a small model.",
"Step one. List the variables with their dimensions in mass M, length L and time T. Power is M L squared over T cubed. Density is M over L cubed. The speed N is one over T. The diameter is a length, and so is the head. The flow rate is L cubed per T. There are six variables, and three fundamental dimensions. Buckingham's pi theorem says the number of dimensionless groups is six minus three, which is three.",
"Step two. Pick three repeating variables. They must together contain M, L, and T, and they must not form a dimensionless group by themselves. A good choice is density rho, speed N, and diameter D. Each of the other three variables, power, flow rate, and head, is multiplied by powers of the repeating variables to make one pi group.",
"Step three. First group: P times rho to the a, N to the b, D to the c. We need all exponents of M, L and T to be zero. For mass, one plus a is zero, so a is minus one. For time, minus three minus b is zero, so b is minus three. For length, two minus three a plus c is zero, so c is minus five. So pi one is P over rho N cubed D to the fifth. This is the power coefficient.",
"Step four. Second group, with the flow rate Q. Mass: a is zero, because Q has no mass. Time: minus one minus b is zero, so b is minus one. Length: three plus c is zero, so c is minus three. So pi two is Q over N D cubed. This is the flow coefficient.",
"Step five. Third group, with the head delta H, which is a length. Mass and time give a and b both zero. Length: one plus c is zero, so c is minus one. So pi three is delta H over D. If the head is written as g times H, an energy per unit mass, the same steps give g H over N squared D squared, the usual head coefficient.",
"To finish. The power coefficient depends on the other two groups: P over rho N cubed D to the fifth equals a function of Q over N D cubed and delta H over D. A small model and the big pump behave alike if pi two and pi three are equal, and then the power follows from pi one. That is the use of the three groups."];
const T=["Welcome: why dimensional analysis","Part 1: variables and dimensions","Part 2: repeating variables","Part 3: group pi 1 (power)","Part 4: group pi 2 (flow)","Part 5: group pi 3 (head)","Result and use"];''',
 draw=r'''const cx=420,cy=110,r=48,a=t*(st>=0?3:0);c.beginPath();c.arc(cx,cy,r,0,7);c.strokeStyle=ink;c.lineWidth=3;c.stroke();for(let k=0;k<4;k++){const an=a+k*Math.PI/2;c.beginPath();c.moveTo(cx,cy);c.quadraticCurveTo(cx+r*.7*Math.cos(an-.4),cy+r*.7*Math.sin(an-.4),cx+r*.95*Math.cos(an+.1),cy+r*.95*Math.sin(an+.1));c.strokeStyle=wl;c.lineWidth=5;c.stroke()}
Tx('N',cx-4,cy+r+18,ink,13,true);Dm(cx+r+16,cy-r,cy+r,mute);Tx('D',cx+r+22,cy+4,mute,13,true);Tx('axial pump rotor',cx-54,cy-r-12,mute,12,true);
const hl=[[],[0,1,2,3,4,5],[1,2,3],[0,1,2,3],[5,1,2,3],[4,1,2,3],[]][st];
Tx('variable',4,TY-38,mute,11);Tx('M',4,TY-8+0,mute,12,true);Tx('L',4,TY+22,mute,12,true);Tx('T',4,TY+52,mute,12,true);
VARS.forEach((v,i)=>{const on=hl.includes(i),x=TX[i]+10,rep=[1,2,3].includes(i)&&st>=2;if(on){c.globalAlpha=.18;c.fillStyle=rep?good:red;c.fillRect(x-14,TY-56,58,130);c.globalAlpha=1}
 Tx(v[0],x+4,TY-34,rep?good:ink,16,true);[1,2,3].forEach((k,j)=>Tx(v[k]===0?'0':String(v[k]),x+8,TY-4+j*30,on?ink:mute,15,on))});
Tx('exponents of M, L, T',4,TY-58,mute,11);
if(st>=3){Tx('M:  1 + a = 0  \u2192  a = \u22121',280,TY-36+0,red,13,true);Tx('T: \u22123 \u2212 b = 0  \u2192  b = \u22123',280,TY-14,red,13,true);Tx('L:  2 \u2212 3a + c = 0  \u2192  c = \u22125',280,TY+8,red,13,true);Tx('\u03c0\u2081 = P / (\u03c1 N\u00b3 D\u2075)',280,TY+36,red,16,true)}
if(st>=4){Tx('M:  a = 0',280,TY-36,red,13,true);Tx('T: \u22121 \u2212 b = 0 \u2192 b = \u22121',280,TY-14,red,13,true);Tx('L:  3 + c = 0 \u2192 c = \u22123',280,TY+8,red,13,true);Tx('\u03c0\u2082 = Q / (N D\u00b3)',280,TY+36,red,16,true)}
if(st>=5){Tx('M:  a = 0,   T:  b = 0',280,TY-36,red,13,true);Tx('L:  1 + c = 0  \u2192  c = \u22121',280,TY-14,red,13,true);Tx('\u03c0\u2083 = \u0394H / D',280,TY+14,red,16,true)}
if(st===0){Tx('5 variables for P  \u2192  3 groups',40,430,ink,15,true);Tx('fewer experiments \u00b7 model to prototype',40,456,mute,13,true)}
if(st===1)Tx('n = 6 variables,  m = 3 dimensions  \u2192  n \u2212 m = 3 groups',40,430,ink,14,true);
if(st===2)Tx('repeating variables: \u03c1, N, D  (contain M, L, T)',40,430,good,14,true);
if(st>=3&&st<6){Tx('\u03c0\u2081 = '+(st>=3?'P/\u03c1N\u00b3D\u2075':'')+(st>=4?'    \u03c0\u2082 = Q/ND\u00b3':'')+(st>=5?'    \u03c0\u2083 = \u0394H/D':''),40,456,ink,14,true)}
if(st===6){Tx('P/(\u03c1N\u00b3D\u2075) = \u03c6 ( Q/ND\u00b3 ,  \u0394H/D )',40,430,red,17,true);Tx('equal \u03c0\u2082 and \u03c0\u2083 in model and prototype \u2192 equal \u03c0\u2081',40,458,mute,13,true)}
Cap(['','six variables, three dimensions, three groups','repeating variables: \u03c1, N, D','\u03c0\u2081 from the power P','\u03c0\u2082 from the flow Q','\u03c0\u2083 from the head \u0394H','the three groups describe the pump'][st]);
''')
P['dimensional-pump'] = r'''
const col=i=>[TX[i]+25,TY-34];
return [
[[0,[420,110],"pump rotor"],[.5,[100,TY-34],"five variables for the power"],[.85,[200,430],"three groups instead"]],
[[0,[col(0)[0],TY-34],"power P"],[.18,[col(1)[0],TY-34],"density"],[.32,[col(2)[0],TY-34],"speed"],[.5,[col(3)[0],TY-34],"diameter"],[.65,[col(4)[0],TY-34],"head"],[.82,[col(5)[0],TY-34],"flow rate"]],
[[0,[col(1)[0],TY-34],"repeating: density"],[.35,[col(2)[0],TY-34],"repeating: speed"],[.7,[col(3)[0],TY-34],"repeating: diameter"]],
[[0,[320,TY-36],"mass gives a"],[.35,[320,TY-14],"time gives b"],[.7,[320,TY+8],"length gives c"],[.95,[320,TY+36],"pi 1"]],
[[0,[320,TY-36],"mass: a = 0"],[.4,[320,TY-14],"time: b = -1"],[.75,[320,TY+8],"length: c = -3"]],
[[0,[320,TY-36],"mass and time: zero"],[.5,[320,TY-14],"length: c = -1"],[.85,[320,TY+14],"pi 3"]],
[[0,[220,430],"power coefficient = function of two groups"],[.6,[220,458],"model and prototype agree"]]][st]'''

# ============================================================ Q7(a)  open channel
lesson(folder='open-channel-economical', tag='AMIE 2026 Q7(a)', marks=10, topic='Open channel flow',
 title='Most economical trapezoidal channel: voice lesson with BUET-pattern solution',
 meta='Interactive 2D lesson: what is the most economical section of an open channel, and the dimensions and discharge of a most economical trapezoidal channel of area 45 m2, side slope 1 H : 2 V, bed slope 1 in 1600, Chezy C = 60. Based on AMIE Basic Fluid Mechanics 2026 Q7(a).',
 h1="Dig the canal that carries the most water for the least digging",
 real="an <b>irrigation or drainage canal</b>. The cost of digging and lining depends on the wetted surface. For a given flow area, one shape has the smallest wetted perimeter, so it has the least friction and carries the most water.",
 hint="The area stays 45 m\u00b2 while the depth changes. The curve shows the wetted perimeter: its lowest point is the most economical section.",
 aria='A trapezoidal channel cross section of fixed area with changing depth and a curve of wetted perimeter against depth',
 card='Trapezoidal channel: the least perimeter for a given area',
 data=r'''const AR=45,ZZ=.5,CZ=60,SL=1/1600;
const SQ=Math.sqrt(1+ZZ*ZZ),KK=2*(SQ-ZZ),YO=Math.sqrt(AR/(KK+ZZ)),BO=KK*YO,RO=YO/2,VO=CZ*Math.sqrt(RO*SL),QO=AR*VO,TOP=BO+2*ZZ*YO,PO=BO+2*YO*SQ;
const n=(x,d)=>x.toFixed(d);
const Pf=y=>AR/y-ZZ*y+2*y*SQ;
const XC=130,YB=235,SC=14,GXA=y=>60+(y-2)/8*410,GYA=p=>490-(p-17)/10*130;
const SOL=[
["<div class='ttl'>Ans. to the Q. No. 7(a)</div>","<u>Given:</u> trapezoidal channel, side slope 1 H : 2 V, so z = 0.5 (horizontal per vertical); bed slope S = 1/1600; area A = 45 m&sup2;; Chezy's C = 60; the section is most economical.","<u>To find:</u> the meaning of the most economical section; the dimensions (b, y) and the discharge Q."],
["<u>Most economical section:</u> for a given area A, bed slope S and roughness, the discharge Q = A C &radic;(RS) is largest when the hydraulic radius R = A/P is largest, that is, when the <b>wetted perimeter P is the smallest</b>. Such a section gives the maximum discharge for a given area, or the least area (and so the least excavation and lining) for a given discharge."],
["<u>Dimensions of the section.</u> With depth y and bed width b,",eq("A = (b + zy) y,   P = b + 2y&radic;(1 + z&sup2;)",1),"Eliminating b = A/y &minus; zy,",eq("P = "+f("A","y")+" &minus; zy + 2y&radic;(1 + z&sup2;)",2),"For minimum P at constant A, dP/dy = 0:",eq("&minus;"+f("A","y&sup2;")+" &minus; z + 2&radic;(1 + z&sup2;) = 0 &nbsp;"+IM+"&nbsp; A = y&sup2;[2&radic;(1 + z&sup2;) &minus; z]",3)],
["Using A = (b + zy) y in (3):",eq("b + zy = y[2&radic;(1 + z&sup2;) &minus; z] &nbsp;"+IM+"&nbsp; b = 2y[&radic;(1 + z&sup2;) &minus; z]",4),"Then P = 2y[&radic;(1 + z&sup2;) &minus; z] + 2y&radic;(1 + z&sup2;) = 4y&radic;(1 + z&sup2;) &minus; 2zy, and so",eq("R = "+f("A","P")+" = "+f("y","2"),5),"(for every most economical trapezoid, the hydraulic radius is half the depth)."],
["<u>Numbers:</u> z = 0.5, &radic;(1 + z&sup2;) = "+n(SQ,4),eq("A = y&sup2;(2 &times; "+n(SQ,4)+" &minus; 0.5) = "+n(KK+ZZ,4)+" y&sup2; = 45",6),eq("y = &radic;"+f("45",n(KK+ZZ,4))+" = "+n(YO,3)+" m",7),eq("b = 2 &times; "+n(YO,3)+" &times; ("+n(SQ,4)+" &minus; 0.5) = "+n(BO,3)+" m",8),"<div class='box'><b>Ans.</b> &nbsp; depth y &asymp; "+n(YO,2)+" m, &nbsp; bed width b &asymp; "+n(BO,2)+" m</div>"],
["<u>Discharge</u> (Chezy): R = y/2 = "+n(RO,3)+" m,",eq("v = C&radic;(RS) = 60 &times; &radic;("+f(n(RO,3),"1600")+") = "+n(VO,3)+" m/s",9),eq("Q = A v = 45 &times; "+n(VO,3)+" = "+n(QO,1)+" m&sup3;/s",10),"<div class='box'><b>Ans.</b> &nbsp; Q &asymp; "+n(QO,1)+" m&sup3;/s</div>"],
["<u>Check:</u> half of the top width, "+n(TOP/2,3)+" m, should equal the sloping side, y&radic;(1 + z&sup2;) = "+n(YO*SQ,3)+" m"+" &nbsp;&#10003;. Also P = "+n(PO,2)+" m and R = A/P = "+n(AR/PO,3)+" m = y/2 &nbsp;&#10003;. "+TH+" the most economical section has b = "+n(BO,2)+" m, y = "+n(YO,2)+" m and carries "+n(QO,1)+" m&sup3;/s."]];
const N=[
"Welcome. A canal carries water, and the engineer decides its shape. For the same area of flow, some shapes are better than others. The picture shows a trapezoidal canal, with sides sloping at one horizontal to two vertical, and a flow area of forty-five square metres. As the depth changes, the width changes too, to keep the area at forty-five. Watch the curve: the wetted perimeter has a lowest point. That is the best shape.",
"Step one. What does most economical mean? The discharge is area times C times the square root of R S. For a given area, a bigger hydraulic radius R, which is area divided by wetted perimeter, gives more flow. So the most economical section has the smallest wetted perimeter. It gives the most discharge for a given area, or needs the least digging for a given discharge.",
"Step two. Find the depth that makes the perimeter smallest. The area is b plus z y, times y, and the perimeter is b plus two y root one plus z squared. Eliminate b using the area. Then differentiate the perimeter with respect to y and put it equal to zero. This leads to A equals y squared times two root one plus z squared, minus z.",
"Step three. Use it to get the width. Put A equals b plus z y, times y, into the last result. We get b equals two y, times root one plus z squared, minus z. Also the perimeter turns out to be four y root one plus z squared minus two z y, and the hydraulic radius is A over P, which equals y over two. This is true for every most economical trapezoid.",
"Step four. Now the numbers. With z equal to zero point five, root one plus z squared is "+n(SQ,3)+". So the area is "+n(KK+ZZ,3)+" y squared, which must equal forty-five. The depth y is "+n(YO,2)+" metres. The bed width is two y times "+n(SQ-ZZ,3)+", which is "+n(BO,2)+" metres. On the graph, the red point sits exactly at the lowest perimeter, "+n(PO,2)+" metres.",
"Step five. The discharge. The hydraulic radius is half the depth, "+n(RO,2)+" metres. The Chezy formula gives v equal to sixty times the square root of "+n(RO,2)+" over sixteen hundred, which is "+n(VO,2)+" metres per second. Multiply by the area, forty-five: the discharge is "+n(QO,1)+" cubic metres per second.",
"Step six. A check. For the most economical trapezoid, half the top width equals the sloping side. Half the top is "+n(TOP/2,2)+", and the sloping side is "+n(YO*SQ,2)+" metres. They match. So the channel has a bed width of "+n(BO,1)+" metres, a depth of "+n(YO,1)+" metres, and carries "+n(QO,0)+" cubic metres per second."];
const T=["Welcome: the best canal shape","Part 1: the meaning","Part 2: minimise the perimeter","Part 3: b and R = y/2","Part 4: depth and width","Part 5: the discharge","Part 6: check and conclude"];''',
 draw=r'''const y=st>=4?YO:2+8*(.5+.5*Math.sin(t*.55-1)),b=AR/y-ZZ*y,top=b+2*ZZ*y,s2=Math.min(1,10/y*1);
const k=SC*Math.min(1,6.2/y*.9),px=u=>XC+u*k,py=u=>YB-u*k;
const Y0=Math.min(y,12);
Poly([[px(-top/2),py(y)],[px(top/2),py(y)],[px(b/2),py(0)],[px(-b/2),py(0)]],wc,ink,3);Ln(px(-top/2),py(y),px(top/2),py(y),wl,2.5);
Tx('b = '+b.toFixed(2)+' m',px(-b/2)+4,py(0)+18,mute,12,true);Dm(px(top/2)+14,py(y),py(0),red);Tx('y = '+y.toFixed(2)+' m',px(top/2)+20,(py(y)+py(0))/2,red,12,true);Tx('1 H : 2 V',px(-top/2)-4,py(y)-8,mute,11);
Tx('A = 45 m\u00b2 (always)',24,48,ink,13,true);Tx('P = '+Pf(y).toFixed(2)+' m',24,68,y===YO?red:wl,13,true);
Cap(['','smallest perimeter: biggest R, biggest flow','minimise P at constant A','b = 2y[\u221a(1+z\u00b2) \u2212 z],  R = y/2','y = 5.09 m,  b = 6.29 m','Chezy: v = C\u221a(RS), Q = Av','half top width = sloping side'][st]);
if(st>=1){const X0=60,Y1=490;Ln(X0,Y1,480,Y1,mute,1.5);Ln(X0,Y1,X0,350,mute,1.5);Tx('depth y (m)',390,Y1+16,mute,12);Tx('wetted perimeter P (m)',6,344,mute,12);[2,4,6,8,10].forEach(v=>{Ln(GXA(v),Y1,GXA(v),Y1+4,mute,1);Tx(String(v),GXA(v)-4,Y1+14,mute,11)});
 c.beginPath();for(let v=2;v<=10;v+=.1){const X=GXA(v),Y=GYA(Pf(v));v>2.01?c.lineTo(X,Y):c.moveTo(X,Y)}c.strokeStyle=ink;c.lineWidth=2.5;c.stroke();
 Dt(GXA(y),GYA(Pf(y)),st>=4?red:wl);if(st>=2){Dt(GXA(YO),GYA(PO),red);Ln(GXA(YO),GYA(PO),GXA(YO),Y1,red,1.5,true);Tx('minimum: y = '+n(YO,2)+', P = '+n(PO,2),GXA(YO)-70,GYA(PO)-14,red,12,true)}}
if(st>=3)Tx('R = A/P = '+n(AR/PO,3)+' m = y/2',24,88,good,13,true);
if(st>=5)Tx('v = '+n(VO,3)+' m/s,   Q = '+n(QO,1)+' m\u00b3/s',24,108,good,14,true);
''')
P['open-channel-economical'] = r'''
const y=YO;
return [
[[0,[XC,YB-60],"trapezoidal canal"],[.5,[XC+110,YB-60],"area is always 45 m\u00b2"],[.85,[GXA(5),GYA(Pf(5))],"perimeter changes with depth"]],
[[0,[XC-70,YB],"water touches the wall: wetted perimeter"],[.7,[24,68],"smallest P gives biggest R"]],
[[0,[GXA(3),GYA(Pf(3))],"shallow: too much perimeter"],[.5,[GXA(YO),GYA(PO)],"the lowest point"],[.85,[GXA(9),GYA(Pf(9))],"deep and narrow: too much perimeter"]],
[[0,[XC+40,YB-80],"half the top = the sloping side"],[.6,[24,88],"R = y/2"]],
[[0,[XC+100,YB-30],"depth 5.09 m"],[.5,[XC,YB+20],"bed width 6.29 m"],[.9,[GXA(YO),GYA(PO)],"on the lowest point of the curve"]],
[[0,[24,88],"R = 2.546 m"],[.5,[24,108],"v = 2.393 m/s"],[.85,[24,108],"Q = 107.7 m\u00b3/s"]],
[[0,[XC+130,YB-60],"half the top width"],[.5,[XC+90,YB-30],"equals the sloping side"],[.85,[24,108],"Q = 107.7 m\u00b3/s"]]][st]'''

# ============================================================ Q7(b)  compressible nozzle
lesson(folder='compressible-nozzle-flow', tag='AMIE 2026 Q7(b)', marks=10, topic='Compressible flow',
 title='Mass flow of a gas through a converging nozzle and the choking condition: voice lesson with BUET-pattern solution',
 meta='Interactive 2D lesson: isentropic flow of a perfect gas from a large reservoir through a converging nozzle; derive the mass flow rate, then show that it is maximum when p/p0 = (2/(gamma+1))^(gamma/(gamma-1)) = 0.528 for air. Based on AMIE Basic Fluid Mechanics 2026 Q7(b).',
 h1="Why a nozzle cannot pass more air, however low the back pressure",
 real="a <b>rocket nozzle</b>, a gas pipeline relief valve, or a compressed-air leak. Lowering the pressure outside the nozzle increases the flow only up to a limit. After that, the flow is <b>choked</b>: the throat passes the sonic speed and the flow rate stays constant.",
 hint="The dot moves along the curve as the back pressure falls. The mass flow rises to a peak at p/p0 = 0.528, then stays flat because the nozzle is choked.",
 aria='A converging nozzle from a reservoir and a curve of mass flow against pressure ratio with a maximum at 0.528',
 card='Converging nozzle: mass flow and choking',
 data=r'''const GM=1.4,RG=287,P0=500e3,T0=300,AN=1e-4;
const RC=Math.pow(2/(GM+1),GM/(GM-1));
const psi=r=>Math.pow(r,2/GM)-Math.pow(r,(GM+1)/GM),PSM=psi(RC);
const mf=r=>Math.sqrt(psi(r)/PSM);
const MC=AN*P0*Math.sqrt(GM/(RG*T0))*Math.pow(2/(GM+1),(GM+1)/(2*(GM-1)));
const n=(x,d)=>x.toFixed(d);
const GX2=r=>60+r*420,GYA2=m=>490-m*130;
const RR2=()=>1-.78*(.5+.5*Math.sin(performance.now()/1000*.6-1.57));
const SOL=[
["<div class='ttl'>Ans. to the Q. No. 7(b)</div>","<u>To find:</u> an expression for the mass flow rate of a compressible fluid (gas) through a converging nozzle from a large reservoir, and the condition for the maximum mass flow rate of air.","<u>Assumptions:</u> perfect gas (p = &rho;RT, constant &gamma;); steady, one-dimensional, isentropic (frictionless and adiabatic) flow; the reservoir is large, so the speed there is zero; reservoir state p<sub>0</sub>, &rho;<sub>0</sub>, T<sub>0</sub>; nozzle exit state p, &rho;, v, area A."],
["<u>Exit velocity.</u> Steady-flow energy equation from the reservoir to the exit (adiabatic, no work):",eq("h<sub>0</sub> = h + "+f("v&sup2;","2")+",   h = c<sub>p</sub>T = "+f("&gamma;","&gamma; &minus; 1")+f("p","&rho;"),1),"Isentropic flow: p/&rho;<sup>&gamma;</sup> = constant, so &rho; = &rho;<sub>0</sub>(p/p<sub>0</sub>)<sup>1/&gamma;</sup>. Then",eq("v = &radic;["+f("2&gamma;","&gamma; &minus; 1")+f("p<sub>0</sub>","&rho;<sub>0</sub>")+"(1 &minus; (p/p<sub>0</sub>)<sup>(&gamma;&minus;1)/&gamma;</sup>)]",2)],
["<u>Mass flow rate:</u> &#7745; = &rho; A v. Using &rho; = &rho;<sub>0</sub>(p/p<sub>0</sub>)<sup>1/&gamma;</sup> and (2), with r = p/p<sub>0</sub>,",eq("&#7745; = A &radic;["+f("2&gamma;","&gamma; &minus; 1")+" p<sub>0</sub>&rho;<sub>0</sub> ( r<sup>2/&gamma;</sup> &minus; r<sup>(&gamma;+1)/&gamma;</sup> )]",3),"With p<sub>0</sub>&rho;<sub>0</sub> = p<sub>0</sub>&sup2;/RT<sub>0</sub>, the flow depends only on the pressure ratio r (for given reservoir state and area)."],
["<u>Condition for maximum flow:</u> for given p<sub>0</sub>, T<sub>0</sub>, A the flow is maximum when &psi;(r) = r<sup>2/&gamma;</sup> &minus; r<sup>(&gamma;+1)/&gamma;</sup> is maximum:",eq(f("d&psi;","dr")+" = "+f("2","&gamma;")+" r<sup>(2/&gamma;) &minus; 1</sup> &minus; "+f("&gamma; + 1","&gamma;")+" r<sup>1/&gamma;</sup> = 0",4)],
["Divide by r<sup>1/&gamma;</sup>:",eq("r<sup>(1/&gamma;) &minus; 1</sup> = "+f("&gamma; + 1","2"),5),"Raise to the power &gamma;/(1 &minus; &gamma;) (i.e. take r<sup>(1 &minus; &gamma;)/&gamma;</sup> = (&gamma;+1)/2 and invert):",eq("<b>"+f("p","p<sub>0</sub>")+" = ("+f("2","&gamma; + 1")+")<sup>&gamma;/(&gamma;&minus;1)</sup></b>",6),"For air, &gamma; = 1.4: p/p<sub>0</sub> = (2/2.4)<sup>3.5</sup> = "+n(RC,4)+" &asymp; 0.528 (the critical pressure ratio)."],
["At this ratio, the velocity at the exit is the speed of sound (Mach number M = 1); the flow is <b>choked</b>. Putting r from (6) into (3):",eq("&#7745;<sub>max</sub> = A p<sub>0</sub> &radic;("+f("&gamma;","RT<sub>0</sub>")+") ("+f("2","&gamma; + 1")+")<sup>(&gamma;+1)/2(&gamma;&minus;1)</sup>",7),"For air, &#7745;<sub>max</sub> = 0.0404 A p<sub>0</sub>/&radic;T<sub>0</sub> (SI units).","<div class='box'><b>Ans.</b> &nbsp; the mass flow is maximum when p/p<sub>0</sub> = [2/(&gamma;+1)]<sup>&gamma;/(&gamma;&minus;1)</sup> = 0.528 for air, where M = 1 at the throat.</div>"],
["<u>Example:</u> A = 1 cm&sup2;, p<sub>0</sub> = 500 kPa, T<sub>0</sub> = 300 K: &#7745;<sub>max</sub> = 0.0404 &times; 10<sup>&minus;4</sup> &times; 5 &times; 10<sup>5</sup>/&radic;300 = "+n(MC,3)+" kg/s. "+TH+" lowering the back pressure below 0.528 p<sub>0</sub> does not increase the flow: the nozzle is choked."]];
const N=[
"Welcome. A large tank holds air at a high pressure p zero. The air escapes through a converging nozzle into a region of lower pressure. Common sense says that lowering the outside pressure should increase the flow without limit. The graph shows something else: the flow rises, reaches a maximum, and then stays constant. We will derive the flow rate and find exactly where the maximum is.",
"Step one. We need the exit speed. The air in the tank is still, and the flow is fast and smooth, so we may treat it as isentropic. The energy equation says the total energy per kilogram is the same, so v squared over two equals the drop in enthalpy. For a perfect gas, this gives v equals the square root of two gamma over gamma minus one, times p zero over rho zero, times one minus p over p zero to the power gamma minus one over gamma. A larger pressure drop gives a faster jet.",
"Step two. Mass flow is density times area times speed. But the density also falls as the pressure falls: rho equals rho zero times p over p zero to the power one over gamma. Combining the density and the speed, we get m dot equals A times the square root of two gamma over gamma minus one, times p zero rho zero, times r to the two over gamma, minus r to the gamma plus one over gamma, where r is p over p zero. Now there are two opposite effects: lower pressure gives more speed, but less density.",
"Step three. Where is the product largest? Differentiate the bracket with respect to r and put the result equal to zero. We obtain two over gamma times r to the two over gamma minus one, equals gamma plus one over gamma times r to the one over gamma.",
"Step four. Divide both sides by r to the one over gamma. We get r to the one over gamma minus one equals gamma plus one over two. Solving for r, the pressure ratio is two over gamma plus one, to the power gamma over gamma minus one. For air, gamma is one point four, and the ratio is zero point five two eight. This is the critical pressure ratio. The red dot on the curve is at this peak.",
"Step five. At this ratio the speed at the exit is exactly the speed of sound, a Mach number of one. Information about a lower pressure outside cannot travel upstream against a sonic flow, so the flow does not change any more. We say the nozzle is choked. The maximum flow for air equals zero point zero four zero four times the area times p zero over root T zero.",
"Step six. For example, with a throat of one square centimetre, a tank pressure of five hundred kilopascals and a temperature of three hundred kelvin, the maximum flow is "+n(MC,3)+" kilograms per second. Lowering the outside pressure below zero point five two eight p zero does not increase this flow."];
const T=["Welcome: a choked nozzle","Part 1: the exit velocity","Part 2: the mass flow rate","Part 3: differentiate for the maximum","Part 4: the critical pressure ratio","Part 5: choking and maximum flow","Part 6: example and conclusion"];''',
 draw=r'''const X0=40,Y1=120;c.beginPath();c.moveTo(X0,Y1-56);c.lineTo(160,Y1-56);c.lineTo(300,Y1-22);c.lineTo(300,Y1+22);c.lineTo(160,Y1+56);c.lineTo(X0,Y1+56);c.closePath();c.fillStyle='rgba(70,140,210,.18)';c.fill();c.strokeStyle=ink;c.lineWidth=4;c.stroke();
Tx('reservoir: p0, T0',50,Y1-62,ink,12,true);Tx('throat',280,Y1-34,mute,12,true);
const r=st>=1?RR2():1,rg=Math.max(r,RC),sp=Math.sqrt(Math.max(0,1-Math.pow(rg,(GM-1)/GM)));
for(let i=0;i<16;i++){const u=((t*(18+80*sp)+i*43)%380),x=X0+8+u,hw=x<160?56:56-(x-160)/140*34,y=Y1+(((i*37)%100)/100*2-1)*Math.min(hw-4,Math.max(0,x>300?22:hw-4));c.fillStyle=wl;c.beginPath();c.arc(Math.min(x,330),y,2.4,0,7);c.fill()}
Ar(300,Y1,330+60*sp,Y1,red,3);Tx('v = '+(sp*Math.sqrt(2*GM/(GM-1)*RG*T0)).toFixed(0)+' m/s',310,Y1+44,red,12,true);
if(st>=1)Tx('back pressure p/p0 = '+r.toFixed(2),330,Y1-40,ink,13,true);
if(st>=5&&r<=RC+.02)Tx('M = 1: choked',330,Y1-60,red,13,true);
Cap(['','energy equation \u2192 v','m = \u03c1 A v','maximise  r^(2/\u03b3) \u2212 r^((\u03b3+1)/\u03b3)','critical ratio p/p0 = (2/(\u03b3+1))^(\u03b3/(\u03b3\u22121))','choked: M = 1 at the throat','max flow 0.0404 A p0 / \u221aT0'][st]);
if(st>=2){const Y0=490;Ln(60,Y0,490,Y0,mute,1.5);Ln(60,Y0,60,340,mute,1.5);Tx('pressure ratio p/p0',300,Y0+16,mute,12);Tx('mass flow / maximum',6,334,mute,12);[0,.5,1].forEach(v=>{Ln(GX2(v),Y0,GX2(v),Y0+4,mute,1);Tx(String(v),GX2(v)-6,Y0+14,mute,11)});
 c.beginPath();for(let i=0;i<=100;i++){const rr=i/100,X=GX2(rr),Y=GYA2(mf(rr));i?c.lineTo(X,Y):c.moveTo(X,Y)}c.strokeStyle=ink;c.lineWidth=2.5;c.setLineDash([5,5]);c.stroke();c.setLineDash([]);
 c.beginPath();for(let i=0;i<=100;i++){const rr=Math.max(i/100,RC),X=GX2(i/100),Y=GYA2(mf(rr));i?c.lineTo(X,Y):c.moveTo(X,Y)}c.strokeStyle=wl;c.lineWidth=3.5;c.stroke();
 const rd=Math.max(r,0),mm=mf(Math.max(rd,RC));Dt(GX2(rd),GYA2(mm),st>=4?red:wl);
 if(st>=4){Dt(GX2(RC),GYA2(1),red);Ln(GX2(RC),GYA2(1),GX2(RC),Y0,red,1.5,true);Tx('p/p0 = '+n(RC,3),GX2(RC)+6,Y0-8,red,12,true);Tx('maximum',GX2(RC)+8,GYA2(1)-10,red,12,true)}
 Tx('real flow: constant below 0.528 (choked)',70,GYA2(1)+34,wl,11,true);Tx('theory only (dashed)',70,Y0-12,mute,11)}
''')
P['compressible-nozzle-flow'] = r'''
const X0=40,Y1=120;
return [
[[0,[X0+60,Y1],"high-pressure reservoir"],[.5,[300,Y1],"the throat"],[.85,[340,Y1],"the jet leaves"]],
[[0,[X0+60,Y1],"air at rest in the tank"],[.5,[300,Y1],"exit speed from the pressure drop"]],
[[0,[300,Y1-34],"area A"],[.4,[GX2(1),GYA2(0)],"no pressure drop: no flow"],[.8,[GX2(RC),GYA2(1)],"flow rises to a peak"]],
[[0,[GX2(RC),GYA2(1)],"slope zero at the maximum"],[.6,[GX2(.2),GYA2(mf(.2))],"theory: falls again"]],
[[0,[GX2(RC),GYA2(1)],"r = 0.528"],[.6,[GX2(RC),490],"the critical pressure ratio"]],
[[0,[300,Y1],"M = 1 at the throat"],[.5,[GX2(.2),GYA2(1)+0],"real flow stays at the maximum"]],
[[0,[GX2(RC),GYA2(1)],"0.117 kg/s for this example"]]][st]'''
