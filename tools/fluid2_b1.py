from fluid2_common import lesson, P

# ============================================================ Q1(c)  gas holder
lesson(folder='gas-holder-pressure', tag='AMIE 2026 Q1(c)', marks=8, topic='Pressure & manometers',
 title='Gas pressure under a piston in metres of water: voice lesson with BUET-pattern solution',
 meta='Interactive 2D lesson: a heavy piston sits on gas in a large holder; find the gas pressure at B in metres of water and the absolute pressure. Pressure under the piston = weight / area, then add the weight of the gas column down to B. Based on AMIE Basic Fluid Mechanics 2026 Q1(c).',
 h1='A piston presses on gas: what pressure reaches the outlet B?',
 real='a <b>gas holder</b> at a gas works: a huge floating piston rests on the gas, and its weight keeps the gas at a steady pressure that pushes gas out through the pipe to the town. Gas is so light that its own weight matters only in a tall holder; here it adds almost all of the pressure at B.',
 hint="The coloured bar at the bottom adds the two parts of the pressure at B: the piston part and the gas-column part.",
 aria='Cross-section of a gas holder with a piston on top, a pipe leading to outlet B, height dimensions, and a stacked bar of pressure parts',
 card='Gas holder: pressure under the piston and at B',
 data=r'''const WT=16000,DD=110,H1=100,H2=25,RG=0.56,G=9.81,PA=101325;
const AA=Math.PI/4*DD*DD,P1=WT*G/AA,DP=RG*G*(H1-H2),PB=P1+DP,HW=PB/(1000*G),PAB=PA+PB;
const n=(x,d)=>x.toFixed(d);
const X0=70,X1=230,YD=330,SK=2.1,yP=YD-H1*SK,yBp=YD-H2*SK,xB=430,BX=60,BW=400;
const SOL=[
["<div class='ttl'>Ans. to the Q. No. 1(c)</div>","<u>Given:</u> piston mass m = 16 &times; 10&sup3; kg; piston diameter D = "+DD+" m; gas density &rho;<sub>g</sub> = "+RG+" kg/m&sup3;; piston underside "+H1+" m and point B "+H2+" m above the base line.","<u>Assumed:</u> no friction, piston open to atmosphere on top; g = 9.81 m/s&sup2;; &rho;<sub>w</sub> = 1000 kg/m&sup3;; standard atmosphere p<sub>atm</sub> = 101.325 kPa; dimensions read in metres as printed.","<u>To find:</u> (i) gauge pressure at B in metres of water; (ii) absolute pressure at B."],
["<u>Solution:</u> The piston is in equilibrium, so the gas pressure under it carries its weight. Area of the piston,",eq("A = "+f("&pi;","4")+" D&sup2; = "+f("&pi;","4")+"("+DD+")&sup2; = "+n(AA,1)+" m&sup2;",1),eq("p<sub>A</sub> = "+f("W","A")+" = "+f("16000 &times; 9.81",n(AA,1))+" = "+n(P1,2)+" Pa",2)],
["The gas has a constant density, so the pressure rises going down by &rho;<sub>g</sub> g &Delta;z. B is lower than the piston by",eq("&Delta;z = "+H1+" &minus; "+H2+" = "+(H1-H2)+" m",3),eq("p<sub>B</sub> = p<sub>A</sub> + &rho;<sub>g</sub> g &Delta;z = "+n(P1,2)+" + "+RG+" &times; 9.81 &times; "+(H1-H2),4),eq("= "+n(P1,2)+" + "+n(DP,1)+" = "+n(PB,1)+" Pa (gauge)",5)],
["Gauge pressure at B in metres of water,",eq("h = "+f("p<sub>B</sub>","&rho;<sub>w</sub> g")+" = "+f(n(PB,1),"1000 &times; 9.81")+" = "+n(HW,4)+" m",6),"<div class='box'><b>Ans.</b> &nbsp; p<sub>B</sub> = "+n(HW,4)+" m of water ("+n(HW*1000,1)+" mm), gauge</div>"],
["<u>Absolute pressure at B:</u> the tank is under standard atmosphere,",eq("p<sub>abs</sub> = p<sub>atm</sub> + p<sub>B</sub> = 101325 + "+n(PB,1)+" = "+n(PAB,1)+" Pa",7),"<div class='box'><b>Ans.</b> &nbsp; p<sub>abs</sub> &asymp; "+n(PAB/1000,2)+" kPa</div>"],
["<u>Check:</u> the gas column gives "+n(DP/PB*100,0)+"% of p<sub>B</sub> and the piston only "+n(P1/PB*100,0)+"%. "+TH+" B reads "+n(HW*1000,1)+" mm of water above the atmosphere, so the absolute pressure is only slightly above 101.325 kPa."]];
const N=[
"Welcome. This is a gas holder, the kind used at a gas works. A heavy piston floats on top of the gas, and a pipe carries gas away to point B. We must find the gas pressure at B, written in metres of water, and then the absolute pressure at B. The tank is huge, one hundred ten metres across, and the gas is very light. Look at the bar at the bottom: it will grow as we add the parts of the pressure.",
"Step one. The piston does not move, so the gas under it pushes up with exactly the weight of the piston. Pressure is force over area. The weight is sixteen thousand times nine point eight one newtons. The area is pi by four times one hundred ten squared, which is "+n(AA,0)+" square metres. Dividing, the pressure under the piston is only "+n(P1,1)+" pascals. That is tiny, because the weight is spread over a very large area.",
"Step two. Now go from the piston down to B. B is "+(H1-H2)+" metres lower, and in a fluid at rest, pressure grows as you go down. The gas has a constant density of zero point five six, so the increase is density times g times height: zero point five six, times nine point eight one, times "+(H1-H2)+". That gives "+n(DP,1)+" pascals. Notice that this is much bigger than the piston part: a tall column of gas, even a light one, weighs a lot. Add them: the gauge pressure at B is "+n(PB,1)+" pascals.",
"Step three. The question wants the answer in metres of water. A column of water of height h has pressure rho w g h, so h equals p divided by one thousand times nine point eight one. This gives "+n(HW,4)+" metres, about "+n(HW*1000,1)+" millimetres of water. This is a very small pressure, the kind you feel when you blow gently on a straw.",
"Step four. The absolute pressure counts from a perfect vacuum. The tank is in standard atmosphere, so we add one hundred one thousand three hundred twenty-five pascals to the gauge pressure. The absolute pressure at B is "+n(PAB,1)+" pascals, which is about "+n(PAB/1000,2)+" kilopascals.",
"Step five. Check the sizes. The gas column supplies about "+n(DP/PB*100,0)+" percent of the pressure at B, and the piston only "+n(P1/PB*100,0)+" percent. So the gauge pressure at B is about "+n(HW*1000,1)+" millimetres of water, and the absolute pressure is only a little above one atmosphere."];
const T=["Welcome: gas under a piston","Part 1: pressure under the piston","Part 2: add the gas column to B","Part 3: in metres of water","Part 4: absolute pressure","Part 5: check and conclude"];''',
 draw=r'''c.globalAlpha=.12;c.fillStyle=ink;c.fillRect(X0,yP+14,X1-X0,YD-yP-14);c.globalAlpha=1;
for(let i=0;i<26;i++){const x=X0+8+((i*53+t*7*(1+i%3))%(X1-X0-16)),y=yP+24+((i*37+Math.sin(t+i)*8+t*4)%(YD-yP-34));c.fillStyle=mute;c.beginPath();c.arc(x,y,1.8,0,7);c.fill()}
const xm=(X0+X1)/2;c.lineJoin='round';
const pip=()=>{c.beginPath();c.moveTo(xm,YD);c.lineTo(xm,YD+22);c.lineTo(xB-70,YD+22);c.lineTo(xB-20,yBp);c.lineTo(xB,yBp)};
pip();c.strokeStyle=ink;c.lineWidth=12;c.stroke();pip();c.strokeStyle=cd;c.lineWidth=8;c.stroke();
c.strokeStyle=ink;c.lineWidth=4;c.beginPath();c.moveTo(X0,yP-40);c.lineTo(X0,YD);c.lineTo(xm-6,YD);c.moveTo(xm+6,YD);c.lineTo(X1,YD);c.lineTo(X1,yP-40);c.stroke();
c.globalAlpha=.75;c.fillStyle=ink;c.fillRect(X0+3,yP,X1-X0-6,14);c.globalAlpha=1;
Ar(xm,yP-44,xm,yP-17,red,3);Tx('W = 16\u00d710\u00b3 kg',xm-120,yP-24,red,12,true);Tx('piston A (D = 110 m)',X0+10,yP+36,ink,12,true);Tx('GAS  \u03c1 = 0.56 kg/m\u00b3',X0+14,YD-34,mute,12,true);
Dt(xB,yBp,ink);Tx('B',xB+10,yBp+4,ink,14,true);Ln(X0-26,YD,xB+6,YD,mute,1.2,true);Tx('base line',X0-26,YD+14,mute,11);
Dm(X0-26,yP+14,YD,mute);Tx('100 m',4,(yP+YD)/2,mute,12,true);Dm(xB+36,yBp,YD,mute);Tx('25 m',xB+42,(yBp+YD)/2+4,mute,12,true);
Ln(X0-26,yP+14,X1+30,yP+14,mute,1,true);Ln(xB-26,yBp,X1+30,yBp,mute,1,true);
if(st>=2){Dm(X1+30,yP+14,yBp,red);Tx('75 m of gas',X1+36,(yP+yBp)/2,red,12,true);Dt(X1-10,yP+14,red);Tx('p_A',X1-34,yP+10,red,12,true)}
Cap(['','p_A = weight / area','p_B = p_A + \u03c1g(75 m)','in metres of water: p_B / (\u03c1_w g)','absolute = atmosphere + gauge','the gas column does most of the work'][st]);
if(st>=1){const w1=Math.max(BW*P1/PB,3),y0=410;Tx('pressure at B (gauge), scale 0 to '+n(PB,0)+' Pa',BX,y0-14,mute,12);
 c.fillStyle=wl;c.globalAlpha=.7;c.fillRect(BX,y0,w1,26);c.globalAlpha=1;Tx('piston '+n(P1,1)+' Pa',BX,y0+44,wl,12,true);
 if(st>=2){c.fillStyle=good;c.globalAlpha=.7;c.fillRect(BX+w1,y0,BW-w1,26);c.globalAlpha=1;Tx('gas column '+n(DP,1)+' Pa',BX+w1+10,y0+62,good,12,true)}
 if(st>=2){c.strokeStyle=ink;c.lineWidth=2;c.strokeRect(BX,y0,BW,26);Tx('p_B = '+n(PB,1)+' Pa = '+n(HW*1000,1)+' mm of water',BX,y0+84,red,13,true)}
 if(st>=4)Tx('absolute p_B = 101325 + '+n(PB,1)+' = '+n(PAB,1)+' Pa',BX,y0+102,ink,13,true)}
''')
P['gas-holder-pressure'] = r'''
const xm=(X0+X1)/2;
return [
[[0,[xm,yP+6],"the piston floats on the gas"],[.4,[xm,YD-60],"gas under the piston"],[.75,[xB,yBp],"B: the outlet"]],
[[0,[xm,yP-30],"weight of the piston, W"],[.45,[xm,yP+7],"it pushes down on the gas"],[.85,[BX+8,413],"p_A = "+n(P1,1)+" Pa: very small"]],
[[0,[X1+30,yP+14],"start at the piston"],[.45,[X1+30,(yP+yBp)/2],"75 m of gas, going down"],[.8,[xB,yBp],"B: pressure is higher here"]],
[[0,[BX+200,413],"piston part + gas part"],[.6,[BX+200,470],"p_B in metres of water"]],
[[0,[BX+100,492],"add the atmosphere"]],
[[0,[BX+300,413],"gas column: most of p_B"],[.6,[BX+8,413],"piston: very little"]]][st]'''

# ============================================================ Q2(a)  pump + jet
lesson(folder='pump-jet-power', tag='AMIE 2026 Q2(a)', marks=12, topic='Pressure & manometers',
 title='Power of a pump feeding a free jet: voice lesson with BUET-pattern solution',
 meta='Interactive 2D lesson: a pump takes water from a pressurised tank (35 kPa gauge) and throws a free jet from a 75 mm nozzle at 45 degrees, rising 6 m. Find the jet speed from projectile motion, then the pump head and power by Bernoulli, efficiency 70 per cent. Based on AMIE Basic Fluid Mechanics 2026 Q2(a).',
 h1='How much power must the pump have to throw the jet 6 m high?',
 real='a pump in a fountain or a fire-fighting monitor. Engineers know how high they want the water to go; from that they find how fast the water must leave the nozzle, and then how much energy the pump must add every second.',
 hint="Follow the jet: its highest point tells the speed. The bars at the bottom show where the energy of the jet comes from: the tank pressure and the pump.",
 aria='Pressurised tank, pump, 45 degree pipe and a free water jet rising 6 metres, with a bar chart of energy heads',
 card='Pump and free jet: find the pump power',
 data=r'''const PT=35000,ZT=1.5,DN=0.075,HJ=6,AN=45,ETA=0.7,G=9.81,GW=9810;
const VY=Math.sqrt(2*G*HJ),V=VY/Math.sin(AN*Math.PI/180),AN2=Math.PI/4*DN*DN,Q=AN2*V,HK=V*V/(2*G),HPR=PT/GW,HP=HK-HPR,PW=GW*Q*HP,PIN=PW/ETA;
const n=(x,d)=>x.toFixed(d);
const SKL=16,PY=300,xN=225,yN=PY-ZT*SKL,xA=xN+VY*VY/G*SKL,yA=yN-HJ*SKL,BX=60,BW=400;
const jx=s=>xN+V*Math.cos(AN*Math.PI/180)*s*SKL,jy=s=>yN-(VY*s-G*s*s/2)*SKL;
const SOL=[
["<div class='ttl'>Ans. to the Q. No. 2(a)</div>","<u>Given:</u> tank surface pressure p<sub>1</sub> = 35 kPa (gauge); tank water level "+ZT+" m above the pump axis; nozzle diameter d = 75 mm; the jet leaves at 45&deg; and its highest point is "+HJ+" m above the nozzle; pump efficiency &eta; = 70%.","<u>Assumed:</u> frictionless flow (no pipe loss); large tank, v<sub>1</sub> &asymp; 0; the nozzle exit is "+ZT+" m above the pump axis (the 45&deg; pipe rises 1.50 m), so z<sub>1</sub> = z<sub>2</sub>; &gamma; = 9810 N/m&sup3;; g = 9.81 m/s&sup2;.","<u>To find:</u> the power required by the pump."],
["<u>Jet speed.</u> At the highest point the vertical speed is zero, so from the nozzle exit",eq("v<sub>y</sub>&sup2; = 2gH = 2 &times; 9.81 &times; "+HJ+" &nbsp;"+IM+"&nbsp; v<sub>y</sub> = "+n(VY,3)+" m/s",1),eq("v = "+f("v<sub>y</sub>","sin 45&deg;")+" = "+f(n(VY,3),"0.7071")+" = "+n(V,2)+" m/s",2)],
["Discharge through the nozzle,",eq("a = "+f("&pi;","4")+"(0.075)&sup2; = "+n(AN2*1e3,3)+" &times; 10<sup>&minus;3</sup> m&sup2;",3),eq("Q = a v = "+n(AN2*1e3,3)+" &times; 10<sup>&minus;3</sup> &times; "+n(V,2)+" = "+n(Q,4)+" m&sup3;/s",4)],
["<u>Energy equation</u> from the tank surface (1) to the nozzle exit (2), with the pump head H<sub>p</sub> added (datum through the pump axis):",eq(f("p<sub>1</sub>","&gamma;")+" + "+f("v<sub>1</sub>&sup2;","2g")+" + z<sub>1</sub> + H<sub>p</sub> = "+f("p<sub>2</sub>","&gamma;")+" + "+f("v<sub>2</sub>&sup2;","2g")+" + z<sub>2</sub>",5),"Here v<sub>1</sub> = 0, p<sub>2</sub> = 0 (jet in air), z<sub>1</sub> = z<sub>2</sub>, v<sub>2</sub> = v. So",eq("H<sub>p</sub> = "+f("v&sup2;","2g")+" &minus; "+f("p<sub>1</sub>","&gamma;"),6)],
["Putting the numbers,",eq("H<sub>p</sub> = "+f(n(V,2)+"&sup2;","2 &times; 9.81")+" &minus; "+f("35000","9810")+" = "+n(HK,2)+" &minus; "+n(HPR,2)+" = "+n(HP,2)+" m",7)],
["Power given to the water, then the power the motor must supply,",eq("P<sub>w</sub> = &gamma; Q H<sub>p</sub> = 9810 &times; "+n(Q,4)+" &times; "+n(HP,2)+" = "+n(PW,0)+" W",8),eq("P = "+f("P<sub>w</sub>","&eta;")+" = "+f(n(PW,0),"0.70")+" = "+n(PIN,0)+" W",9),"<div class='box'><b>Ans.</b> &nbsp; P &asymp; "+n(PIN/1000,1)+" kW</div>"],
["<u>Check:</u> the tank pressure already gives "+n(HPR,2)+" m of the "+n(HK,2)+" m needed, so the pump adds "+n(HP,2)+" m. "+TH+" a pump of about "+n(PIN/1000,1)+" kW input is required."]];
const N=[
"Welcome. A closed tank holds water under a pressure of thirty-five kilopascals. A pump pulls water from the tank and pushes it through a pipe that rises at forty-five degrees to a nozzle, seventy-five millimetres wide. The jet that comes out climbs six metres above the nozzle. How much power must the pump have, if it is seventy percent efficient? We work backwards: from the height of the jet to its speed, then to the energy the water needs.",
"Step one. The highest point of the jet is where it stops rising, so the upward speed there is zero. A stone thrown up with upward speed v y reaches a height H where v y squared equals two g H. With H equal to six metres, v y is "+n(VY,2)+" metres per second. But the jet leaves at forty-five degrees, so the upward part is only the speed times sine forty-five. Dividing, the speed of the jet at the nozzle is "+n(V,2)+" metres per second.",
"Step two. Flow rate is area times speed. The nozzle area is pi by four times zero point zero seven five squared, about four point four two times ten to the minus three square metres. Multiply by "+n(V,2)+" metres per second: the discharge is zero point zero six eight cubic metres per second, that is, sixty-eight litres every second.",
"Step three. Now the energy. Write Bernoulli's equation from the tank surface, point one, to the nozzle exit, point two, and add the energy that the pump gives, called H p. At the surface the water is almost still. At the nozzle the pressure is atmospheric, so the gauge pressure is zero. The tank surface and the nozzle are at the same height above the pump, so the height terms cancel. What remains: H p equals v squared over two g, minus p one over gamma. The pump supplies the energy that the tank pressure does not.",
"Step four. Put in the numbers. The speed head is "+n(V,2)+" squared over nineteen point six two, which is "+n(HK,2)+" metres. The tank pressure is worth thirty-five thousand over nine thousand eight hundred ten, which is "+n(HPR,2)+" metres of water. So the pump must add "+n(HP,2)+" metres. Look at the bars: the long bar is the jet's energy, and the pump fills what the tank pressure leaves.",
"Step five. Power equals weight flow times head: gamma times Q times H p. That is nine thousand eight hundred ten times zero point zero six seven eight times "+n(HP,2)+", which is "+n(PW,0)+" watts delivered to the water. The pump is seventy percent efficient, so the input power is "+n(PW,0)+" divided by zero point seven: about "+n(PIN,0)+" watts, which is "+n(PIN/1000,1)+" kilowatts.",
"Step six. Check. The jet needs "+n(HK,2)+" metres of head. The tank pressure gives "+n(HPR,2)+" metres, and the pump adds the remaining "+n(HP,2)+" metres. So the power required is about "+n(PIN/1000,1)+" kilowatts."];
const T=["Welcome: a pump and a jet","Part 1: jet speed from its height","Part 2: the flow rate","Part 3: the energy equation","Part 4: the pump head","Part 5: the power","Part 6: check and conclude"];''',
 draw=r'''c.fillStyle=wc;c.fillRect(20,yN-6,100,PY+30-(yN-6));c.strokeStyle=ink;c.lineWidth=4;c.beginPath();c.moveTo(20,yN-50);c.lineTo(20,PY+30);c.lineTo(120,PY+30);c.lineTo(120,yN-50);c.stroke();
Ln(20,yN-6,120,yN-6,wl,2.5);for(let i=0;i<4;i++)Ar(34+i*24,yN-48,34+i*24,yN-12,red,2);Tx('35 kPa gauge',30,yN-56,red,12,true);
Dm(106,yN-6,PY,mute);Tx('1.5 m',62,(yN+PY)/2+4,ink,12,true);
const px=[[140,PY],[188,PY],[232,PY],[xN,yN]];c.lineJoin='round';
const pip=()=>{c.beginPath();c.moveTo(120,PY);c.lineTo(xN-ZT*SKL,PY);c.lineTo(xN,yN)};pip();c.strokeStyle=ink;c.lineWidth=16;c.stroke();pip();c.strokeStyle=wc;c.lineWidth=11;c.stroke();
c.beginPath();c.arc(160,PY,17,0,7);c.fillStyle=cd;c.fill();c.strokeStyle=ink;c.lineWidth=3;c.stroke();Tx('P',156,PY+4,ink,13,true);Tx('pump',142,PY+38,mute,12,true);
Tx('D = 150 mm',100,PY+56,mute,11);Tx('D = 75 mm',xN-46,PY+22,mute,11);
const jmax=st>=1?VY/G*2.1:0;c.beginPath();for(let i=0;i<=60;i++){const s=jmax*i/60,X=jx(s),Y=jy(s);i?c.lineTo(X,Y):c.moveTo(X,Y)}c.strokeStyle=wl;c.lineWidth=5;c.stroke();
if(st>=1){Dt(xA,yA,red);Tx('highest point: v_y = 0',xA-70,yA-12,red,12,true);Dm(xA+30,yA,yN,red);Tx('6 m',xA+36,(yA+yN)/2,red,13,true);Ln(xN,yN,xA+30,yN,mute,1,true);
 Ar(xN,yN,xN+34*Math.cos(Math.PI/4),yN-34*Math.sin(Math.PI/4),good,3);Tx('v = '+n(V,2)+' m/s',xN+44,yN-34,good,12,true);Tx('45\u00b0',xN+38,yN-4,mute,11)}
if(st>=2)Tx('Q = a v = '+n(Q,4)+' m\u00b3/s',280,yN+50,wl,13,true);
Cap(['','at the top the vertical speed is zero','Q = a \u00d7 v','Bernoulli with the pump added: tank \u2192 nozzle','how much head must the pump add?','P = \u03b3 Q Hp / \u03b7','the tank gives part, the pump gives the rest'][st]);
if(st>=3){const y0=400,W2=BW/HK,hh=24;Tx('heads in metres of water',BX,y0-16,mute,12);
 c.fillStyle=good;c.globalAlpha=.7;c.fillRect(BX,y0,HK*W2,hh);c.globalAlpha=1;Tx('jet: v\u00b2/2g = '+n(HK,2)+' m',BX+6,y0+16,ink,12,true);
 if(st>=4){c.fillStyle=red;c.globalAlpha=.6;c.fillRect(BX,y0+34,HPR*W2,hh);c.fillStyle=wl;c.fillRect(BX+HPR*W2,y0+34,HP*W2,hh);c.globalAlpha=1;
  Tx('tank '+n(HPR,2),BX+4,y0+50,ink,12,true);Tx('pump adds '+n(HP,2)+' m',BX+HPR*W2+8,y0+50,ink,12,true)}
 if(st>=5)Tx('P_water = '+n(PW,0)+' W;  input = '+n(PIN,0)+' W',BX,y0+88,red,14,true)}
''')
P['pump-jet-power'] = r'''
return [
[[0,[70,yN+30],"water in the tank under 35 kPa"],[.4,[160,PY],"the pump"],[.75,[xA,yA],"the jet climbs 6 m"]],
[[0,[xA,yA],"top: vertical speed = 0"],[.45,[xN+20,yN-14],"v_y is only part of the speed"],[.8,[xN+60,yN-24],"v = "+n(V,2)+" m/s"]],
[[0,[xN,yN],"the nozzle: d = 75 mm"],[.6,[330,yN+50],"Q = "+n(Q,4)+" m\u00b3/s"]],
[[0,[70,yN-6],"point 1: tank surface, v = 0"],[.45,[xN,yN],"point 2: nozzle, p = 0"],[.85,[160,PY],"the pump adds head Hp"]],
[[0,[BX+150,412],"jet energy: "+n(HK,2)+" m"],[.45,[BX+HPR*BW/HK/2,446],"from the tank pressure"],[.8,[BX+HPR*BW/HK+HP*BW/HK/2,446],"the pump adds this"]],
[[0,[BX+100,488],"power to the water"],[.7,[BX+260,488],"divide by 0.70"]],
[[0,[BX+150,412],"jet needs "+n(HK,2)+" m"],[.5,[BX+HPR*BW/HK+HP*BW/HK/2,446],"pump: "+n(HP,2)+" m"],[.85,[160,PY],"about 8.0 kW input"]]][st]'''

# ============================================================ Q4(a)  hinged gate
lesson(folder='hinged-gate-weight', tag='AMIE 2026 Q4(a)', marks=8, topic='Hydrostatic force on surfaces',
 title='Hinged inclined gate held by a weight: voice lesson with BUET-pattern solution',
 meta='Interactive 2D lesson: water pushes on a 2 m gate hinged at the surface and inclined at 45 degrees. Find the hydrostatic force and its centre of pressure, take moments about the hinge to get the balancing weight W per metre width, and decide whether the equilibrium is stable. Based on AMIE Basic Fluid Mechanics 2026 Q4(a).',
 h1='Water pushes a gate: what weight holds it shut?',
 real='a <b>sluice gate</b> or a flap gate in a canal or dam. Water pressure grows with depth, so the push is bigger near the bottom of the gate. The gate must be held by a hinge and a counterweight, and the engineer must know the size of the push and where it acts.',
 hint="Red arrows are the water pressure on the gate: longer at the bottom. The big red arrow is the total force F at the centre of pressure.",
 aria='A 2 metre gate inclined at 45 degrees, hinged at the water surface, with pressure arrows and a hanging weight on a horizontal arm',
 card='Hinged gate at 45 degrees held by a weight',
 data=r'''const L=2,TR=Math.PI/4,GAR=2,GW=9810;
const HC=L*Math.sin(TR)/2,FF=GW*HC*L,YP=2*L/3,MM=FF*YP,WW=MM/GAR;
const n=(x,d)=>x.toFixed(d);
const SC=60,HX=330,HY=120,GXE=HX-L*SC*Math.cos(TR),GYE=HY+L*SC*Math.sin(TR),WX=HX+GAR*SC;
const gp=s=>[HX-s*SC*Math.cos(TR),HY+s*SC*Math.sin(TR)];
const MW=th=>GW*L*L*L*Math.sin(th)/3/1000;
const tqx=d=>60+(d-20)/60*420,tqy=m=>490-m/30*120;
const SOL=[
["<div class='ttl'>Ans. to the Q. No. 4(a)</div>","<u>Given:</u> gate length L = 2 m, inclined at &theta; = 45&deg; to the horizontal, hinged at the water surface; weight W acts at a horizontal distance 2 m from the hinge.","<u>Assumed:</u> unit width (1 m); weight of the gate neglected; the water surface is at the hinge; &gamma; = 9810 N/m&sup3;.","<u>To find:</u> (i) W per metre width for equilibrium; (ii) whether the equilibrium is stable."],
["<u>Solution:</u> Hydrostatic force on the gate, F = &gamma; h&#772; A. The depth of the centroid and the area are",eq("h&#772; = "+f("L","2")+" sin 45&deg; = "+n(HC,3)+" m",1),eq("A = L &times; 1 = 2 m&sup2;",2),eq("F = 9810 &times; "+n(HC,3)+" &times; 2 = "+n(FF,0)+" N",3)],
["<u>Centre of pressure.</u> The pressure is zero at the hinge and grows linearly, a triangle, so F acts at two-thirds of the length from the hinge:",eq("y<sub>p</sub> = "+f("2","3")+" L = "+f("2","3")+" &times; 2 = "+n(YP,3)+" m (along the gate)",4)],
["<u>Moments about the hinge.</u> The force F acts normal to the gate, so its moment arm is y<sub>p</sub>. The weight W has arm 2 m. For equilibrium",eq("W &times; 2 = F &times; y<sub>p</sub>",5),eq("W = "+f(n(FF,0)+" &times; "+n(YP,3),"2")+" = "+n(WW,0)+" N",6),"<div class='box'><b>Ans.</b> &nbsp; W &asymp; "+n(WW/1000,2)+" kN per metre width</div>"],
["<u>Stability.</u> Give the gate a small turn, so that &theta; changes. Then, for any &theta;,",eq("M<sub>water</sub> = F y<sub>p</sub> = "+f("&gamma; L&sup3; sin&theta;","3")+" = "+n(MW(TR),2)+" sin&theta;/sin 45&deg; kN&middot;m",7),"while the moment of the hanging weight stays W &times; 2 = "+n(MM/1000,2)+" kN&middot;m (its arm is fixed)."],
["If &theta; increases, sin&theta; grows, so M<sub>water</sub> becomes larger than 2W: the net moment turns the gate further in the same direction. If &theta; decreases, M<sub>water</sub> falls below 2W and the weight turns the gate further back. In both cases the disturbance grows."],
["<div class='box'><b>Ans.</b> &nbsp; The gate is in <b>unstable</b> equilibrium (the net moment follows the disturbance instead of opposing it).</div>",TH+" W = "+n(WW/1000,2)+" kN/m holds the gate exactly at 45&deg;, but it cannot hold it there on its own."]];
const N=[
"Welcome. This is a gate in a canal. Water is on its upper side, the gate is two metres long and tilted at forty-five degrees, and it is hinged at the top, right at the water surface. A weight W hangs on an arm, two metres from the hinge, and balances the water. We must find W for each metre of width, and then decide whether this balance is stable. Notice the red arrows: the pressure is zero at the hinge and bigger lower down.",
"Step one. The total push of water on a flat surface is the specific weight, times the depth of the centre of the gate, times the area. The gate is two metres long, so its centre is one metre along it. The depth of the centre is one times sine forty-five, which is "+n(HC,2)+" metres. For a one-metre width the area is two square metres. So F equals nine thousand eight hundred ten times "+n(HC,2)+" times two, which is "+n(FF,0)+" newtons.",
"Step two. Where does this push act? Not at the middle, because the pressure is bigger at the bottom. The pressure forms a triangle, zero at the hinge and largest at the lower end. The centre of a triangle load is at two thirds of the way. So the force acts "+n(YP,2)+" metres from the hinge along the gate. This point is called the centre of pressure.",
"Step three. The gate is in balance, so the turning effects about the hinge must cancel. Water force times its arm, "+n(YP,2)+" metres, equals the weight W times its arm, two metres. The force is already at right angles to the gate, so the arm is just the distance along the gate. So W equals "+n(FF,0)+" times "+n(YP,3)+" divided by two, which is "+n(WW,0)+" newtons, about "+n(WW/1000,2)+" kilonewtons for each metre of width.",
"Step four. Now stability. A balance is stable if, after a small push, it comes back. Let the gate tilt a little. The turning effect of the water is gamma L cubed times sine theta over three. This depends on the angle theta. The turning effect of the hanging weight does not change, because its arm stays two metres. The graph at the bottom shows the water curve and the weight line, meeting at forty-five degrees.",
"Step five. Look at the graph. If the gate tilts a little to a larger angle, the water curve is above the weight line. Water wins, and turns the gate even more. If the gate tilts to a smaller angle, the water curve is below the line. The weight wins and turns it back even further. In both cases, the disturbance grows, like a pencil balanced on its tip.",
"Step six. So the answer: W is about "+n(WW/1000,2)+" kilonewtons per metre, and the equilibrium is unstable. The weight balances the gate exactly at forty-five degrees, but a small disturbance would make it swing away, so a stop or a control is needed in practice."];
const T=["Welcome: a hinged gate","Part 1: force of the water","Part 2: centre of pressure","Part 3: moments give W","Part 4: stability: two moments","Part 5: reading the graph","Part 6: conclude"];''',
 draw=r'''Poly([[40,HY],[HX,HY],[GXE,GYE],[40,GYE]],wc,null);Ln(40,HY,HX,HY,wl,2.5);Tx('Water',70,HY+34,wl,13,true);
c.globalAlpha=.25;c.fillStyle=ink;Poly([[40,GYE],[GXE,GYE],[GXE-50,GYE+36],[40,GYE+36]],ink,null);c.globalAlpha=1;
Ln(HX,HY,GXE,GYE,ink,7);Ln(HX,HY,WX,HY,ink,4);Dh(HY-26,HX,WX,mute);Tx('arm 2 m',(HX+WX)/2-24,HY-32,mute,12,true);
c.fillStyle=cd;c.beginPath();c.arc(HX,HY,8,0,7);c.fill();c.strokeStyle=ink;c.lineWidth=3;c.stroke();Tx('hinge',HX-10,HY-14,ink,12,true);
Ln(WX,HY,WX,HY+40,ink,2);c.fillStyle=ink;c.fillRect(WX-14,HY+40,28,28);Tx('W',WX-5,HY+59,cd,14,true);Ar(WX,HY+70,WX,HY+104,red,3);
Tx('45\u00b0',HX-52,HY+16,mute,12,true);Tx('gate, L = 2 m',GXE-14,GYE+58,mute,12,true);
if(st>=1)for(let k=1;k<=6;k++){const s=k/6*L,p=gp(s),al=s/L*62,dx=.7071,e=[p[0],p[1]],a0=[p[0]-dx*al,p[1]-dx*al];Ar(a0[0]-4,a0[1]+4,e[0]-4,e[1]+4,red,2)}
if(st>=2){const p=gp(YP),pc=gp(YP);Ar(pc[0]-52,pc[1]-52,pc[0],pc[1],red,5);Dt(pc[0],pc[1],red);Tx('F = '+n(FF,0)+' N',pc[0]-120,pc[1]-58,red,13,true);Tx('y_p = '+n(YP,2)+' m (2/3 L)',pc[0]-6,pc[1]+30,red,12,true)}
Cap(['','F = \u03b3 \u00d7 (depth of centroid) \u00d7 area','centre of pressure at 2/3 of the way down','moments about the hinge: W\u00d72 = F\u00d7y_p','two moments: water depends on the angle','read the graph: disturbance grows','equilibrium is unstable'][st]);
if(st>=3)Tx('W = '+n(WW,0)+' N per metre',WX-150,HY+150,good,13,true);
if(st>=4){const X0=60,Y0=490;Ln(X0,Y0,480,Y0,mute,1.5);Ln(X0,Y0,X0,360,mute,1.5);Tx('angle \u03b8 (degrees)',390,Y0+16,mute,12);Tx('moment, kN\u00b7m',6,352,mute,12);
 [20,45,80].forEach(d=>{Ln(tqx(d),Y0,tqx(d),Y0+4,mute,1);Tx(String(d),tqx(d)-8,Y0+14,mute,11)});
 c.beginPath();for(let d=20;d<=80;d+=2){const X=tqx(d),Y=tqy(MW(d*Math.PI/180));d==20?c.moveTo(X,Y):c.lineTo(X,Y)}c.strokeStyle=red;c.lineWidth=3;c.stroke();Tx('water: \u03b3L\u00b3 sin\u03b8/3',tqx(50),tqy(MW(1.05))-26,red,12,true);
 Ln(tqx(20),tqy(MM/1000),tqx(80),tqy(MM/1000),good,3);Tx('weight: 2W (constant)',tqx(24),tqy(MM/1000)+16,good,12,true);Dt(tqx(45),tqy(MM/1000),ink);
 if(st>=5){const d=45+10*Math.sin(t*1.6),X=tqx(d),Y=tqy(MW(d*Math.PI/180));Dt(X,Y,ink);Tx(d>45?'water wins \u2192 \u03b8 grows':'weight wins \u2192 \u03b8 shrinks',X-70,Y-34,ink,12,true)}}
''')
P['hinged-gate-weight'] = r'''
const p1=gp(L),p2=gp(YP);
return [
[[0,[HX,HY],"the hinge, at the water surface"],[.35,[p1[0],p1[1]],"the gate: L = 2 m, 45\u00b0"],[.7,[WX,HY+54],"the weight W hangs on an arm"]],
[[0,gp(.4),"small pressure near the top"],[.5,gp(1.7),"bigger pressure lower down"],[.85,[p2[0]-52,p2[1]-52],"total push F = "+n(FF,0)+" N"]],
[[0,[p2[0],p2[1]],"centre of pressure"],[.55,gp(.7),"2/3 of the length from the hinge"]],
[[0,[HX,HY],"turn about the hinge"],[.35,gp(YP),"F, arm "+n(YP,2)+" m"],[.7,[WX,HY+54],"W, arm 2 m"]],
[[0,[tqx(45),tqy(MM/1000)],"water moment = weight moment"],[.6,[tqx(60),tqy(MW(1.05))],"water moment grows with the angle"]],
[[0,[tqx(55),tqy(MW(.96))],"bigger angle: water wins"],[.5,[tqx(35),tqy(MW(.61))],"smaller angle: weight wins"]],
[[0,[WX,HY+54],"W = "+n(WW/1000,2)+" kN/m"],[.6,[tqx(45),tqy(MM/1000)],"balanced, but unstable"]]][st]'''

# ============================================================ Q5(b)  reservoir pipe
lesson(folder='pipe-loss-reservoir', tag='AMIE 2026 Q5(b)', marks=12, topic='Pipe flow & losses',
 title='Flow from a reservoir through a long pipe: voice lesson with BUET-pattern solution',
 meta='Interactive 2D lesson: water flows from a reservoir (30 m head) through a 150 m commercial steel pipe of 145 mm with an entrance loss and a valve. Use the Moody diagram and the energy equation, iterating on the friction factor, to find the flow rate and the head loss. Based on AMIE Basic Fluid Mechanics 2026 Q5(b).',
 h1='A long pipe from a reservoir: how much water really flows?',
 real='a <b>water supply pipeline</b> from a reservoir to a town. The 30 m of height is the energy available. Pipe friction, the entrance and the valve use up energy as the water moves, so the real flow is smaller than the ideal one.',
 hint="The coloured bar at the bottom shows where the 30 m of head goes: friction, entrance, valve and the speed of the water leaving the pipe. The curve is the Moody friction factor.",
 aria='Reservoir with a long pipe and valve, a friction factor curve against Reynolds number and a bar showing the head budget',
 card='Reservoir and pipe: friction factor by iteration',
 data=r'''const HH=30,DP=.145,LP=150,EP=.046e-3,NU=1.14e-6,KE=0.5,KV=5,G=9.81;
const RR=EP/DP,AP=Math.PI/4*DP*DP,KT=KE+KV;
const col=Re=>{let f=.02;for(let i=0;i<80;i++)f=Math.pow(-2*Math.log10(RR/3.7+2.51/(Re*Math.sqrt(f))),-2);return f};
const vel=f=>Math.sqrt(2*G*HH/(1+KT+f*LP/DP));
const n=(x,d)=>x.toFixed(d),r4=x=>Math.round(x*1e4)/1e4;
const V1=vel(.02),R1=V1*DP/NU,F1=r4(col(R1));
const V2=vel(F1),R2=V2*DP/NU,F2=r4(col(R2));
const VF=vel(F2),RF=VF*DP/NU,QF=VF*AP,KEH=VF*VF/(2*G),HF=F2*LP/DP*KEH,HMN=KT*KEH,HLT=HF+HMN;
const BX0=60,BW0=400;
const lx=r=>60+(Math.log10(r)-5)/(Math.log10(2e6)-5)*400,ly=f=>490-(f-.012)/.018*125;
const SOL=[
["<div class='ttl'>Ans. to the Q. No. 5(b)</div>","<u>Given:</u> reservoir head H = "+HH+" m; pipe D = 145 mm, L = 150 m, commercial steel; entrance loss K<sub>e</sub> = "+KE+"; valve K<sub>v</sub> = "+KV+"; &nu; = 1.14 &times; 10<sup>&minus;6</sup> m&sup2;/s; discharge to the atmosphere.","<u>Assumed:</u> roughness of commercial steel &epsilon; = 0.046 mm (Moody diagram table); large reservoir, v<sub>1</sub> = 0; g = 9.81 m/s&sup2;.","<u>To find:</u> the head loss and the flow rate Q."],
["<u>Relative roughness:</u>",eq(f("&epsilon;","D")+" = "+f("0.046","145")+" = "+n(RR,6)+" &asymp; 0.00032",1),"<u>Energy equation</u> from the reservoir surface (1) to the pipe exit (2), datum through the pipe:",eq("H = "+f("v&sup2;","2g")+" + "+f("f L","D")+f("v&sup2;","2g")+" + (K<sub>e</sub> + K<sub>v</sub>)"+f("v&sup2;","2g"),2)],
["Solving for the speed,",eq("v = "+"&radic;"+"("+f("2gH","1 + K<sub>e</sub> + K<sub>v</sub> + fL/D")+")  with  L/D = "+n(LP/DP,1),3),"<u>Trial 1.</u> Assume f = 0.020: v = "+n(V1,3)+" m/s, so",eq("Re = "+f("vD","&nu;")+" = "+f(n(V1,3)+" &times; 0.145","1.14 &times; 10<sup>&minus;6</sup>")+" = "+n(R1,0),4),"Moody diagram at Re = "+n(R1/1e5,2)+" &times; 10<sup>5</sup> and &epsilon;/D = 0.00032: f = "+n(F1,4)+"."],
["<u>Trial 2.</u> Use f = "+n(F1,4)+": v = "+n(V2,3)+" m/s,",eq("Re = "+n(R2,0)+"  &nbsp;"+IM+"&nbsp;  f = "+n(F2,4)+" (Moody)",5),"The value of f has settled at "+n(F2,4)+" (the change is below the reading accuracy of the diagram)."],
["<u>Final speed and flow rate:</u>",eq("v = &radic;("+f("2 &times; 9.81 &times; 30","1 + 5.5 + "+n(F2,4)+" &times; "+n(LP/DP,1))+") = "+n(VF,3)+" m/s",6),eq("Q = A v = "+f("&pi;","4")+"(0.145)&sup2; &times; "+n(VF,3)+" = "+n(QF,4)+" m&sup3;/s",7),"<div class='box'><b>Ans.</b> &nbsp; Q &asymp; "+n(QF,4)+" m&sup3;/s = "+n(QF*1000,1)+" L/s</div>"],
["<u>Head loss:</u> with v&sup2;/2g = "+n(KEH,3)+" m,",eq("h<sub>f</sub> = f "+f("L","D")+f("v&sup2;","2g")+" = "+n(F2,4)+" &times; "+n(LP/DP,1)+" &times; "+n(KEH,3)+" = "+n(HF,2)+" m",8),eq("h<sub>minor</sub> = (0.5 + 5) &times; "+n(KEH,3)+" = "+n(HMN,2)+" m",9),eq("h<sub>L</sub> = h<sub>f</sub> + h<sub>minor</sub> = "+n(HLT,2)+" m",10),"<div class='box'><b>Ans.</b> &nbsp; total head loss &asymp; "+n(HLT,1)+" m (pipe friction "+n(HF,1)+" m)</div>"],
["<u>Check:</u> "+n(HLT,2)+" + "+n(KEH,2)+" (exit speed head) = "+n(HLT+KEH,2)+" m = H &nbsp;&#10003;. Re = "+n(RF,0)+" is turbulent, as the Moody diagram assumes. "+TH+" the pipe delivers about "+n(QF*1000,0)+" L/s."]];
const N=[
"Welcome. A reservoir stands thirty metres above a long pipe. The pipe is one hundred fifty metres long and one hundred forty-five millimetres wide. The water has to pass through an entrance, which wastes some energy, a valve, which wastes more, and the rough wall of the pipe. We must find the flow rate and the head loss. The trouble is that the friction factor depends on the speed, and the speed depends on the friction factor, so we will solve by trial.",
"Step one. First, the pipe roughness. Commercial steel has a roughness of zero point zero four six millimetres. Divided by the diameter, one hundred forty-five millimetres, this gives zero point zero zero zero three two. Next, the energy equation from the reservoir surface to the pipe exit. The thirty metres of head is used for three things: the speed head of the water leaving, the friction in the pipe, and the minor losses at the entrance and the valve.",
"Step two. Solve for v. Everything is multiplied by v squared over two g, so v is the square root of two g H, divided by one plus the K values plus f L over D. The length over diameter is "+n(LP/DP,0)+". Start with a guess for f, say zero point zero two. This gives a speed of "+n(V1,2)+" metres per second, and a Reynolds number of "+n(R1/1e5,1)+" times ten to the five. On the Moody diagram, for that Reynolds number and our roughness, f reads about "+n(F1,4)+". The curve at the bottom shows this.",
"Step three. Our first guess was not exact, so repeat with f equal to "+n(F1,4)+". The speed becomes "+n(V2,2)+" metres per second, and the Reynolds number is "+n(R2/1e5,2)+" times ten to the five. Reading the Moody diagram again, f is "+n(F2,4)+". It has stopped changing, so we accept f equal to "+n(F2,4)+".",
"Step four. Final speed. Two times nine point eight one times thirty is five hundred eighty-eight point six. The bottom is one plus five point five plus "+n(F2,4)+" times "+n(LP/DP,0)+". Taking the square root, v is "+n(VF,2)+" metres per second. The flow rate is area times speed: "+n(QF,4)+" cubic metres per second, that is "+n(QF*1000,0)+" litres every second.",
"Step five. Head loss. The speed head is "+n(KEH,2)+" metres. Friction in the pipe is f L over D times this, "+n(HF,1)+" metres. The entrance and the valve together, with K equal to five point five, give "+n(HMN,1)+" metres. The total head loss is "+n(HLT,1)+" metres. Look at the bar: friction is the biggest part, then the valve and entrance, and only a small part is left as the speed of the water.",
"Step six. Check. The losses of "+n(HLT,1)+" metres, plus the exit speed head of "+n(KEH,2)+" metres, add up to thirty metres, the whole head. The Reynolds number is about "+n(RF/1e5,1)+" times ten to the five, so the flow is turbulent as assumed. The pipe delivers about "+n(QF*1000,0)+" litres per second, and the head loss is about "+n(HLT,1)+" metres."];
const T=["Welcome: a long pipe","Part 1: roughness and energy equation","Part 2: first trial","Part 3: second trial","Part 4: speed and flow rate","Part 5: head loss","Part 6: check and conclude"];''',
 draw=r'''c.fillStyle=wc;c.fillRect(24,70,130,200);Ln(24,70,154,70,wl,2.5);c.strokeStyle=ink;c.lineWidth=4;c.beginPath();c.moveTo(24,60);c.lineTo(24,270);c.lineTo(154,270);c.lineTo(154,60);c.stroke();
Dm(40,70,262,mute);Tx('30 m',6,170,mute,12,true);Ln(24,262,500,262,mute,1,true);
c.fillStyle=wc;c.fillRect(154,252,330,20);c.strokeStyle=ink;c.lineWidth=3;c.strokeRect(154,252,330,20);
for(let i=0;i<9;i++){const x=154+((t*40*(i%2+1)+i*38)%330);c.fillStyle=wl;c.beginPath();c.arc(x,262+((i*5)%9-4),2.4,0,7);c.fill()}
Tx('entrance K = 0.5',120,318,mute,12,true);Dt(154,262,ink);
c.fillStyle=ink;Poly([[400,246],[420,246],[400,278],[420,278]],ink,null);Ln(410,246,410,226,ink,3);Ln(400,226,420,226,ink,3);Tx('valve K = 5',384,216,mute,12,true);
Dh(292,154,484,mute);Tx('L = 150 m,  D = 145 mm,  commercial steel',200,288,mute,12,true);
Ar(484,262,510,262,wl,3);Tx('to air',478,246,mute,11);
Cap(['','\u03b5/D = 0.00032; energy equation','guess f \u2192 v \u2192 Re \u2192 Moody \u2192 new f','second trial: f has settled','v and Q','where the 30 m of head goes','check: losses + exit head = 30 m'][st]);
if(st>=2&&st<=4||st===1){const Y0=490;Ln(60,Y0,470,Y0,mute,1.5);Ln(60,Y0,60,355,mute,1.5);Tx('Reynolds number (log scale)',280,Y0+16,mute,11);Tx('f',44,352,mute,12,true);
 [1e5,1e6].forEach(r=>{Ln(lx(r),Y0,lx(r),Y0+4,mute,1);Tx(r==1e5?'10\u2075':'10\u2076',lx(r)-8,Y0+14,mute,11)});[.015,.02,.025,.03].forEach(f2=>{Ln(56,ly(f2),60,ly(f2),mute,1);Tx(String(f2),20,ly(f2)+4,mute,10)});
 c.beginPath();for(let i=0;i<=60;i++){const r=1e5*Math.pow(20,i/60),X=lx(r),Y=ly(col(r));i?c.lineTo(X,Y):c.moveTo(X,Y)}c.strokeStyle=ink;c.lineWidth=2.5;c.stroke();Tx('Moody curve, \u03b5/D = 0.00032',230,ly(.0235),ink,12,true);
 if(st>=2){Dt(lx(R1),ly(F1),red);Tx('trial 1: f = '+n(F1,4),lx(R1)-30,ly(F1)-12,red,12,true)}
 if(st>=3){Dt(lx(R2),ly(F2),good);Tx('trial 2: f = '+n(F2,4),lx(R2)-20,ly(F2)+22,good,12,true)}}
if(st>=5){const y0=380,s=BW0/HH;Tx('the 30 m of head',BX0,y0-14,mute,12);let x=BX0;
 [[HF,'friction '+n(HF,1),red],[0.5*KEH,'',wl],[5*KEH,'valve',wl],[KEH,'',good]].forEach((e,i)=>{c.fillStyle=e[2];c.globalAlpha=.65;c.fillRect(x,y0,e[0]*s,26);c.globalAlpha=1;if(i==0)Tx('friction '+n(HF,1)+' m',x+6,y0+17,ink,12,true);if(i==2)Tx('0.5 & 5: '+n(HMN,1)+' m',x-70+e[0]*s/2,y0+46,ink,12,true);if(i==3)Tx('exit '+n(KEH,2),x-20,y0+66,ink,11,true);x+=e[0]*s});
 c.strokeStyle=ink;c.lineWidth=2;c.strokeRect(BX0,y0,BW0,26);Tx('total head loss = '+n(HLT,2)+' m',BX0,y0+94,red,14,true);Tx('Q = '+n(QF,4)+' m\u00b3/s',BX0,y0+114,good,14,true)}
''')
P['pipe-loss-reservoir'] = r'''
return [
[[0,[89,70],"reservoir: 30 m above the pipe"],[.4,[154,262],"entrance"],[.7,[410,262],"valve"],[.9,[500,262],"water leaves into the air"]],
[[0,[100,300],"roughness 0.046 mm / 145 mm"],[.5,[330,288],"L/D = 1034"]],
[[0,[lx(R1),ly(F1)],"trial 1: f = 0.02 \u2192 Re = "+n(R1/1e5,1)+"\u00d710\u2075"],[.7,[lx(R1),ly(F1)-30],"Moody: f = "+n(F1,4)]],
[[0,[lx(R2),ly(F2)],"trial 2: f = "+n(F2,4)],[.7,[330,ly(.0275)],"f has settled"]],
[[0,[330,262],"v = "+n(VF,2)+" m/s"],[.6,[484,262],"Q = "+n(QF,4)+" m\u00b3/s"]],
[[0,[BX0+HF*BW0/HH/2,393],"pipe friction"],[.5,[BX0+(HF+3*KEH)*BW0/HH,393],"entrance and valve"],[.85,[BX0+BW0,393],"exit speed head"]],
[[0,[BX0+BW0/2,393],"losses + exit = 30 m"],[.6,[330,262],"Q about 83 L/s"]]][st]'''
