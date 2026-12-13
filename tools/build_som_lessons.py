#!/usr/bin/env python3
"""Strength of Materials lessons. Run: python3 tools/build_som_lessons.py"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import add_ui
TPL = open(os.path.join(ROOT,'tools','lesson_template.html')).read()
HEAD = """const ink=css('--ink'),mute=css('--mute'),wire=css('--wire'),good=css('--good'),red=css('--red');c.clearRect(0,0,520,520);
const Tx=(s,x,y,col,sz)=>{c.fillStyle=col||ink;c.font='bold '+(sz||13)+'px system-ui';c.fillText(s,x,y)};
const Ln=(a,b,d,e,col,w)=>{c.strokeStyle=col||ink;c.lineWidth=w||2;c.beginPath();c.moveTo(a,b);c.lineTo(d,e);c.stroke()};
const Ar=(a,b,d,e,col,w)=>{Ln(a,b,d,e,col,w);const g=Math.atan2(e-b,d-a);c.fillStyle=col;c.beginPath();c.moveTo(d,e);c.lineTo(d-10*Math.cos(g-.4),e-10*Math.sin(g-.4));c.lineTo(d-10*Math.cos(g+.4),e-10*Math.sin(g+.4));c.fill()};
"""
L=[]
# ---------------- Q1
L.append(dict(folder='beam-overhang-sfd-bmd', q='Q1', h1='An overhanging beam: what happens inside it',
 title='Axial force, shear force and bending moment diagrams of an overhanging beam',
 real='a balcony or a footbridge that sticks out past its support. The designer must know where the inside forces are largest to choose the right size and place the steel.',
 hint='Top: the loaded beam. Middle: shear force. Bottom: bending moment. The moving line shows one cut section.',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 1</div>","<u>Given:</u> AB = 4 m with w = 20 kN/m; BC = 2 m; point load 20 kN at C; A hinge, B roller.","<u>To draw:</u> AFD, SFD and BMD."],
["<u>Solution:</u> &Sigma;M<sub>A</sub> = 0:",eq("R<sub>B</sub>(4) = (20&times;4)(2) + 20(6) = 280",1),eq(TH+" R<sub>B</sub> = 70 kN (&uarr;)"),eq("&Sigma;F<sub>y</sub> = 0: R<sub>A</sub> = 80 + 20 &minus; 70 = 30 kN (&uarr;)",2)],
["<u>Axial force:</u> there is no horizontal load, so &Sigma;F<sub>x</sub> = 0 gives A<sub>x</sub> = 0.",eq(TH+" N = 0 everywhere (AFD is a zero line)")],
["<u>Shear force:</u> for 0 &le; x &lt; 4,",eq("V = 30 &minus; 20x",3),"V<sub>A</sub> = +30 kN; V just left of B = &minus;50 kN; just right of B = &minus;50 + 70 = +20 kN, constant up to C.",eq("V = 0 &rArr; x = 1.5 m",4)],
["<u>Bending moment:</u> for 0 &le; x &le; 4,",eq("M = 30x &minus; 10x&sup2;",5),eq("M<sub>max</sub> = 30(1.5) &minus; 10(1.5)&sup2; = 22.5 kN&middot;m"),eq("M<sub>B</sub> = 30(4) &minus; 10(4)&sup2; = &minus;40 kN&middot;m"),"For BC, M = &minus;20(6 &minus; x), so M<sub>C</sub> = 0. From (5), M = 0 at x = 3 m (point of contraflexure)."],
["<div class='box'><b>Ans.</b> N = 0; V<sub>max</sub> = 50 kN (left of B); +M<sub>max</sub> = 22.5 kN&middot;m at x = 1.5 m; &minus;M<sub>max</sub> = 40 kN&middot;m at B.</div>"]];
const N=["This beam rests on a hinge at A and a roller at B, and it hangs two metres beyond B. We need the axial force, shear force and bending moment diagrams.",
"First find the support reactions. Take moments about A. The spread load is eighty kilonewtons acting at two metres. B carries seventy kilonewtons, so A carries thirty.",
"All the loads are vertical. Nothing pushes or pulls along the beam, so the axial force is zero everywhere.",
"Cut the beam at distance x. The shear starts at plus thirty and falls by twenty for every metre. It reaches minus fifty just before B, jumps up by the reaction of seventy, and stays at twenty up to C.",
"The bending moment changes at a rate equal to the shear. So it is largest where the shear is zero, at one point five metres. It becomes minus forty at B, and returns to zero at the free end.",
"Remember: the biggest moment is over support B, so the top of the beam is in tension there."];
const T=["Welcome","Reactions","Axial force","Shear force","Bending moment","Answer"];
const X=x=>60+x*70,Vx=x=>x<4?30-20*x:20,Mx=x=>x<=4?30*x-10*x*x:-20*(6-x);''',
 draw=r'''const u=(performance.now()/1000*.8)%6;
c.fillStyle=wire;c.fillRect(X(0),90,420,14);for(let x=0;x<=4;x+=.4)Ar(X(x),55,X(x),88,red,1.5);Tx('20 kN/m',X(1.6),45,red);Ar(X(6),40,X(6),88,red,3);Tx('20 kN',X(6)-50,35,red);
['A','B','C'].forEach((s,i)=>Tx(s,X([0,4,6][i])-4,140));if(st>=1){Ar(X(0),135,X(0),106,good,3);Tx('30',X(0)+8,128,good);Ar(X(4),135,X(4),106,good,3);Tx('70',X(4)+8,128,good)}
if(st==2)Tx('AFD: N = 0 along A to C',150,170,good,15);
const curve=(fn,y0,k,col)=>{Ln(X(0),y0,X(6),y0,mute,1);c.strokeStyle=col;c.lineWidth=3;c.beginPath();c.moveTo(X(0),y0);for(let i=0;i<=600;i++)c.lineTo(X(i/100),y0-k*fn(i/100));c.lineTo(X(6),y0);c.stroke()};
if(st>=3){curve(Vx,250,1.2,wire);Tx('SFD (kN)',8,180);Tx('+30',20,218);Tx('-50',X(4)-32,325);Tx('+20',X(5),220)}
if(st>=4){curve(Mx,400,1.6,good);Tx('BMD (kN.m)',8,350);Tx('+22.5',X(1.5)-18,355);Tx('-40',X(4)-12,485);Tx('0 at x = 3',X(3)-30,418,mute,11)}
Ln(X(u),85,X(u),490,red,1);Tx('x = '+u.toFixed(1)+' m',390,510,mute)'''))
# ---------------- Q2
L.append(dict(folder='principal-stress', q='Q2', h1='Turn the element: find the biggest stresses',
 title='Principal stresses and maximum in-plane shear stress',
 real='a point on a boiler wall, a shaft or a bridge girder. The stress you see depends on the direction you look, and cracks start in the worst direction.',
 hint='The square turns. Watch how the normal and shear stress on its right face change.',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 2</div>","<u>Given:</u> &sigma;<sub>x</sub> = +80 MPa, &sigma;<sub>y</sub> = &minus;120 MPa, &tau;<sub>xy</sub> = &minus;40 MPa (tension and upward shear on the right face are positive)."],
["<u>Solution:</u>",eq("&sigma;<sub>avg</sub> = "+f("80 + (&minus;120)","2")+" = &minus;20 MPa",1),eq("R = &radic;(100&sup2; + 40&sup2;) = 107.70 MPa",2)],
["<u>(a) Principal stresses:</u>",eq("&sigma;<sub>1,2</sub> = &sigma;<sub>avg</sub> &plusmn; R"),eq("&sigma;<sub>1</sub> = 87.7 MPa, &sigma;<sub>2</sub> = &minus;127.7 MPa",3)],
["<u>Orientation:</u>",eq("tan 2&theta;<sub>p</sub> = "+f("2&tau;<sub>xy</sub>","&sigma;<sub>x</sub> &minus; &sigma;<sub>y</sub>")+" = "+f("&minus;80","200")+" = &minus;0.4"),eq("&theta;<sub>p1</sub> = &minus;10.9&deg; (clockwise), &theta;<sub>p2</sub> = 79.1&deg;",4),"Shear stress on these planes is zero."],
["<u>(b) Maximum in-plane shear:</u>",eq("&tau;<sub>max</sub> = R = 107.7 MPa",5),eq("tan 2&theta;<sub>s</sub> = &minus;"+f("&sigma;<sub>x</sub> &minus; &sigma;<sub>y</sub>","2&tau;<sub>xy</sub>")+" = 2.5"),eq("&theta;<sub>s</sub> = 34.1&deg;, &minus;55.9&deg;",6),"At &theta; = 34.1&deg;, &tau; = &minus;107.7 MPa; at &minus;55.9&deg;, &tau; = +107.7 MPa. Normal stress on both = &minus;20 MPa."],
["<div class='box'><b>Ans.</b> &sigma;<sub>1</sub> = 87.7 MPa, &sigma;<sub>2</sub> = &minus;127.7 MPa at &theta;<sub>p</sub> = &minus;10.9&deg;, 79.1&deg;; &tau;<sub>max</sub> = 107.7 MPa, &sigma;<sub>avg</sub> = &minus;20 MPa at &theta;<sub>s</sub> = 34.1&deg;, &minus;55.9&deg;.</div>","In the script, sketch both rotated elements as shown in the figure."]];
const N=["A small square of material is pulled with eighty megapascals sideways, squeezed with one hundred and twenty vertically, and sheared with forty. We turn it to find the worst directions.",
"First the average normal stress is minus twenty. Then the radius of Mohr's circle is one hundred and seven point seven.",
"The principal stresses are the average plus and minus the radius. That is eighty seven point seven in tension, and one hundred and twenty seven point seven in compression.",
"Turn the element ten point nine degrees clockwise. Now the shear disappears and only principal stresses remain.",
"Now turn to thirty four point one degrees anticlockwise. The shear is at its maximum, and each face also carries the average stress.",
"Write both answers and draw both rotated elements in your script."];
const T=["Welcome","Average and radius","Principal stresses","Principal angle","Maximum shear","Answer"];''',
 draw=r'''const goal=[0,0,-10.9,-10.9,34.1,null][st],d=goal===null?((Math.floor(performance.now()/3000)%2)?34.1:-10.9):goal;
window.th=(window.th||0)+(d-(window.th||0))*.05;const a=window.th*Math.PI/180,s=-20+100*Math.cos(2*a)-40*Math.sin(2*a),s2=-40-s,t=-100*Math.sin(2*a)-40*Math.cos(2*a);
c.save();c.translate(260,210);c.rotate(-a);c.fillStyle=wire;c.globalAlpha=.25;c.fillRect(-70,-70,140,140);c.globalAlpha=1;c.strokeStyle=ink;c.lineWidth=2;c.strokeRect(-70,-70,140,140);
[[0,s],[Math.PI,s],[-Math.PI/2,s2],[Math.PI/2,s2]].forEach(([r,v],i)=>{c.save();c.rotate(r);const n=18+Math.abs(v)*.5;if(Math.abs(v)>1)v>0?Ar(73,0,73+n,0,good,3):Ar(73+n,0,73,0,red,3);if(Math.abs(t)>1){const k=(i<2?-1:1)*Math.sign(t)*45;Ar(82,-k,82,k,mute,2)}c.restore()});c.restore();
Tx('angle = '+window.th.toFixed(1)+' deg',190,400,ink,15);Tx('normal (x face) = '+s.toFixed(1)+' MPa',150,430,s>0?good:red,15);Tx('normal (y face) = '+s2.toFixed(1)+' MPa',150,455,s2>0?good:red,15);Tx('shear = '+t.toFixed(1)+' MPa',150,480,mute,15);Tx('green: tension, red: compression',150,505,mute,11)'''))
# ---------------- Q3
L.append(dict(folder='cantilever-elastic-curve', q='Q3', h1='How far does the free end of a cantilever sag?',
 title='Elastic curve, slope and deflection of a cantilever',
 real='a balcony slab or a sign bracket. It must not only be strong, it must not sag too much.',
 hint='The beam is fixed on the right. The sag is drawn much larger than real.',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 3</div>","<u>Given:</u> L = 3 m; at free end A a 10 kN downward load and a 10 kN&middot;m counterclockwise couple; E = 200 GPa; I = 65.0&times;10<sup>6</sup> mm<sup>4</sup>.","<u>To find:</u> elastic curve, &theta;<sub>A</sub> and v<sub>A</sub>."],
["<u>Solution:</u> x is measured from A; v is positive upward. At section x,",eq("M = &minus;10x &minus; 10 &nbsp; (kN&middot;m)",1),eq("EI v'' = M = &minus;10x &minus; 10",2)],
["Integrating twice,",eq("EI v' = &minus;5x&sup2; &minus; 10x + C<sub>1</sub>",3),eq("EI v = &minus;"+f("5x&sup3;","3")+" &minus; 5x&sup2; + C<sub>1</sub>x + C<sub>2</sub>",4)],
["<u>Boundary conditions</u> at the fixed end, x = 3 m:",eq("v' = 0 &rArr; C<sub>1</sub> = 75"),eq("v = 0 &rArr; C<sub>2</sub> = &minus;135"),"<u>Elastic curve:</u>",eq("v = "+f("1","EI")+" (&minus;"+f("5x&sup3;","3")+" &minus; 5x&sup2; + 75x &minus; 135)",5)],
["EI = 200&times;10<sup>6</sup> &times; 65&times;10<sup>&minus;6</sup> = 13000 kN&middot;m&sup2;. At x = 0,",eq("&theta;<sub>A</sub> = "+f("75","13000")+" = 0.00577 rad"),eq("v<sub>A</sub> = "+f("&minus;135","13000")+" = &minus;0.01038 m")],
["<div class='box'><b>Ans.</b> &theta;<sub>A</sub> = 0.00577 rad (counterclockwise); v<sub>A</sub> = 10.38 mm downward.</div>"]];
const N=["A three metre cantilever is fixed at the right. At the free end there is a ten kilonewton load and a ten kilonewton metre couple.",
"Cut at distance x from the free end. Both the load and the couple bend the beam downward like a frown, so the moment is negative.",
"E I times the curvature equals the moment. Integrate once for slope, and again for deflection.",
"The wall does not allow any slope or movement. These two facts give the two constants.",
"Now put x equal to zero. The end slopes by about zero point zero zero five eight radian and sags ten point four millimetres.",
"Write the elastic curve first, then the slope and deflection with units and directions."];
const T=["Welcome","Moment","Integrate","Boundary conditions","Slope and deflection","Answer"];''',
 draw=r'''const k=(Math.sin(performance.now()/900)+1)/2,a=st<3?k:1,V=x=>(-5*x*x*x/3-5*x*x+75*x-135)/13000,X=x=>80+x*120,Y=x=>200-V(x)*9000*a;
c.fillStyle=mute;c.fillRect(440,130,18,190);Ln(X(0),200,X(3),200,mute,1);c.strokeStyle=wire;c.lineWidth=12;c.beginPath();for(let i=0;i<=60;i++)c.lineTo(X(i/20),Y(i/20));c.stroke();
Ar(X(0),Y(0)-90,X(0),Y(0)-8,red,4);Tx('10 kN',X(0)-20,Y(0)-98,red);c.strokeStyle=red;c.lineWidth=3;c.beginPath();c.arc(X(0),Y(0),34,4.3,1.9,true);c.stroke();Ar(X(0)-16,Y(0)+30,X(0)-8,Y(0)+33,red,3);Tx('10 kN.m',8,Y(0)+55,red);Tx('A',X(0)+10,Y(0)+28);
Tx('3 m',245,185,mute);if(st>=1){Ln(X(0),400,X(3),400,mute,1);c.fillStyle=good;c.globalAlpha=.3;c.beginPath();c.moveTo(X(0),400);c.lineTo(X(0),420);c.lineTo(X(3),480);c.lineTo(X(3),400);c.fill();c.globalAlpha=1;Tx('M diagram: -10 to -40 kN.m',150,390,good)}
if(st>=4)Tx('sag at A = 10.38 mm, slope = 0.00577 rad',80,340,ink,14)'''))
# ---------------- Q4
L.append(dict(folder='box-beam-bending', q='Q4', h1='Bending stress in a wooden box beam',
 title='Bending stress at points A and B of a glued box beam',
 real='a hollow timber girder. Material far from the middle does most of the work, so a hollow section saves wood.',
 hint='Left: the cross section. Right: the stress grows in a straight line from the neutral axis.',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 4</div>","<u>Given:</u> M = 20 kN&middot;m; outer size 200 mm &times; 300 mm; inner hollow 160 mm &times; 250 mm.","<u>Assumed from Fig. 4:</u> A is on the top outer face, B on the inner face of the bottom board."],
["<u>Solution:</u> by symmetry the neutral axis is at mid-height.",eq("I = "+f("200(300)&sup3; &minus; 160(250)&sup3;","12")+" = 241.67&times;10<sup>6</sup> mm<sup>4</sup>",1)],
["Flexure formula:",eq("&sigma; = "+f("My","I"),2)],
["<u>At A</u>, y = 150 mm:",eq("&sigma;<sub>A</sub> = "+f("20&times;10<sup>6</sup> &times; 150","241.67&times;10<sup>6</sup>")+" = 12.41 MPa (compression)")],
["<u>At B</u>, y = 125 mm:",eq("&sigma;<sub>B</sub> = "+f("20&times;10<sup>6</sup> &times; 125","241.67&times;10<sup>6</sup>")+" = 10.34 MPa (tension)")],
["<div class='box'><b>Ans.</b> &sigma;<sub>A</sub> = 12.41 MPa (C), &sigma;<sub>B</sub> = 10.34 MPa (T).</div>","Draw a small volume element at A with arrows pushing in, and one at B with arrows pulling out."]];
const N=["Four boards are glued into a hollow box, bent by twenty kilonewton metres. We need the stress at A and B.",
"The section is symmetrical, so the neutral axis is in the middle. Take the full rectangle and subtract the hole to get the second moment of area.",
"Bending stress equals moment times distance from the neutral axis, divided by I.",
"A is at the top, one hundred and fifty millimetres away. It is squeezed by twelve point four megapascals.",
"B is one hundred and twenty five millimetres below. It is stretched by ten point three megapascals.",
"Finish by drawing the two small elements with their arrows."];
const T=["Welcome","Second moment of area","Flexure formula","Point A","Point B","Answer"];''',
 draw=r'''c.fillStyle=wire;c.fillRect(60,110,160,240);c.clearRect(76,130,128,200);Ln(30,230,480,230,mute,1);Tx('N.A.',32,222,mute);Tx('200 mm',115,375);Tx('300 mm',8,100);
const dot=(y,s,col)=>{c.fillStyle=col;c.beginPath();c.arc(140,y,7,0,7);c.fill();Tx(s,152,y+5,col,16)};dot(110,'A',red);dot(330,'B',good);
Ln(370,110,370,350,ink,2);Ln(320,110,420,350,mute,2);const g=(performance.now()/60)%9;for(let y=-150;y<=150;y+=30){if(!y)continue;const w=y/3;Ar(370-w,230-y,370,230-y,y>0?red:good,2)}
if(st>=3)Tx('A: 12.41 MPa (C)',300,95,red,15);if(st>=4)Tx('B: 10.34 MPa (T)',300,385,good,15);
if(st>=5){[[120,red,'A',1],[330,good,'B',0]].forEach(([x,col,s,inw])=>{c.strokeStyle=ink;c.strokeRect(x,430,40,40);Tx(s,x+15,455);inw?(Ar(x-35-g,450,x-2,450,col,3),Ar(x+75+g,450,x+42,450,col,3)):(Ar(x-2,450,x-35-g,450,col,3),Ar(x+42,450,x+75+g,450,col,3))})}'''))
# ---------------- Q5
L.append(dict(folder='t-beam-glue-shear', q='Q5', h1='How strong must the glue be?',
 title='Maximum shear stress in the glue of a T beam',
 real='two planks glued into a T joist. When it bends, the planks try to slide on each other and the glue holds them.',
 hint='Top: the loaded beam. Bottom: the T section with the glue line in red.',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 5</div>","<u>Given:</u> span 8 m; w = 6.5 kN/m on the right 4 m; flange 150&times;30 mm, web 30&times;150 mm.","<u>To find:</u> maximum shear stress in the glue."],
["<u>Solution:</u> total load = 26 kN, acting 2 m from the right support.",eq("R<sub>L</sub> = "+f("26&times;2","8")+" = 6.5 kN, R<sub>R</sub> = 19.5 kN"),eq(TH+" V<sub>max</sub> = 19.5 kN",1)],
["<u>Neutral axis</u> from the bottom:",eq("y&#772; = "+f("4500(75) + 4500(165)","9000")+" = 120 mm",2)],
["<u>Second moment of area:</u>",eq("I = "+f("30(150)&sup3;","12")+" + 4500(45)&sup2; + "+f("150(30)&sup3;","12")+" + 4500(45)&sup2;"),eq("I = 27.0&times;10<sup>6</sup> mm<sup>4</sup>",3)],
["For the flange above the seam, t = 30 mm,",eq("Q = 4500 &times; 45 = 202500 mm&sup3;",4),eq("&tau; = "+f("VQ","It")+" = "+f("19500 &times; 202500","27&times;10<sup>6</sup> &times; 30")+" = 4.875 MPa")],
["<div class='box'><b>Ans.</b> Maximum shear stress in the glue = 4.88 MPa.</div>"]];
const N=["A beam made of two boards is loaded on its right half. We need the largest shear stress in the glue.",
"Find the reactions. The right support carries nineteen and a half kilonewtons, and that is the largest shear force.",
"Locate the neutral axis. It is one hundred and twenty millimetres above the bottom.",
"Add the second moment of area of the web and the flange, using the parallel axis theorem.",
"Q is the area of the flange times its distance from the neutral axis. Then use V Q over I t.",
"The glue must safely resist about four point nine megapascals."];
const T=["Welcome","Shear force","Neutral axis","Second moment","Glue stress","Answer"];''',
 draw=r'''c.fillStyle=wire;c.fillRect(60,90,400,16);for(let x=260;x<=460;x+=25)Ar(x,50,x,88,red,2);Tx('6.5 kN/m',325,42,red);Tx('4 m',150,128,mute);Tx('4 m',350,128,mute);
if(st>=1){Ar(60,150,60,108,good,3);Tx('6.5',68,148,good);Ar(460,150,460,108,good,3);Tx('19.5 kN',395,148,good)}
c.fillStyle=wire;c.fillRect(160,240,200,40);c.fillRect(240,280,40,200);const s=(performance.now()/300)%6;Ln(240,280,280,280,red,5);Tx('glue',288,297,red);
if(st>=2){Ln(130,320,390,320,mute,1);Tx('N.A. 120 mm above bottom',20,340,mute)}
if(st>=4){Ar(225-s,268,285-s,268,red,3);Ar(295+s,292,235+s,292,red,3);Tx('4.88 MPa',300,370,red,18)}'''))
PTR={
'beam-overhang-sfd-bmd':r'''return [[[0,[X(0),97],"A: hinge"],[.5,[X(4),97],"B: roller"]],[[0,[X(0),125],"R_A = 30 kN"],[.6,[X(4),125],"R_B = 70 kN"]],[[0,[260,170],"N = 0"]],[[0,[X(0),214],"+30"],[.4,[X(4),310],"-50"],[.75,[X(5),226],"+20"]],[[0,[X(1.5),364],"max +22.5"],[.5,[X(4),464],"-40 at B"],[.85,[X(6),400],"zero at C"]],[[0,[X(4),464],"largest moment"]]][st]''',
'principal-stress':r'''return [[[0,[260,210],"the element"]],[[0,[260,430],"average = -20"]],[[0,[350,210],"principal faces"]],[[0,[260,400],"-10.9 deg"],[.6,[260,480],"shear = 0"]],[[0,[260,400],"34.1 deg"],[.5,[260,480],"maximum shear"]],[[0,[260,210],"sketch both"]]][st]''',
'cantilever-elastic-curve':r'''return [[[0,[80,200],"free end A"]],[[0,[260,440],"moment is negative"]],[[0,[260,200],"elastic curve"]],[[0,[440,200],"fixed: no slope, no sag"]],[[0,[80,295],"10.38 mm down"]],[[0,[260,340],"answer"]]][st]''',
'box-beam-bending':r'''return [[[0,[140,110],"A"],[.6,[140,330],"B"]],[[0,[140,230],"rectangle minus hole"]],[[0,[370,170],"stress grows with y"]],[[0,[320,110],"top: compression"]],[[0,[411,330],"bottom: tension"]],[[0,[140,450],"element A"],[.5,[350,450],"element B"]]][st]''',
't-beam-glue-shear':r'''return [[[0,[260,280],"glue seam"]],[[0,[460,125],"V max = 19.5 kN"]],[[0,[260,320],"neutral axis"]],[[0,[260,380],"web"],[.5,[200,260],"flange"]],[[0,[200,260],"area for Q"],[.6,[260,280],"4.88 MPa"]],[[0,[260,280],"answer"]]][st]'''}
# register pointer targets permanently in add_ui.py
p=os.path.join(ROOT,'tools','add_ui.py'); s=open(p).read()
import re
block="# SOM-PTRS\nPTRS.update(%r)\n" % PTR
s=re.sub(r"# SOM-PTRS\nPTRS\.update\(.*\n",'',s)
s=s.replace("START, END = '<!--ui-start-->'", block+"START, END = '<!--ui-start-->'",1); open(p,'w').write(s)
for k in L:
    h=TPL.replace('../../../subjects/math1/index.html','../../../subjects/som/index.html').replace('&larr; Mathematics-I lessons','&larr; Strength of Materials lessons')
    tag='AMIE Oct 2024 '+k['q']
    for a,b in dict(TITLE=k['title'],META=k['title']+'. '+tag,TAGMARKS=tag+' &middot; 12.5 marks',TOPLINE='Strength of Materials &middot; '+tag,H1=k['h1'],REAL=k['real'],HINT=k['hint'],ARIA=k['title'],DATA=k['data'],DRAW='function draw(){'+HEAD+k['draw']+'}\n').items():
        h=h.replace('{{%s}}'%a,b)
    assert '{{' not in h
    d=os.path.join(ROOT,'lessons','som',k['folder']); os.makedirs(d,exist_ok=True); open(os.path.join(d,'lesson.html'),'w').write(h)
    add_ui.patch(k['folder'],PTR[k['folder']],'som')
