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
# ---------------- Q6
L.append(dict(folder='column-buckling', q='Q6', h1='Why a thin column suddenly bends sideways',
 title='Allowable load of a fixed-ended hollow column against buckling',
 real='a steel post under a roof or a mezzanine floor. It can bend sideways long before the steel is crushed.',
 hint='Left: the fixed-fixed column (bending exaggerated). Right: the hollow section.',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 6</div>","<u>Given:</u> L = 5 m, both ends fixed; section 100&times;50 mm, wall 10 mm; f<sub>y</sub> = 345 MPa; F.S. = 2.","<u>Assumed:</u> E = 200 GPa."],
["<u>Solution:</u>",eq("A = 100(50) &minus; 80(30) = 2600 mm&sup2;",1),eq("I<sub>min</sub> = "+f("100(50)&sup3; &minus; 80(30)&sup3;","12")+" = 861667 mm<sup>4</sup>",2)],
["For both ends fixed, K = 0.5:",eq("KL = 0.5 &times; 5000 = 2500 mm",3)],
["<u>Euler's formula:</u>",eq("P<sub>cr</sub> = "+f("&pi;&sup2;EI","(KL)&sup2;")+" = "+f("&pi;&sup2;(200000)(861667)","2500&sup2;")+" = 272.1 kN",4)],
["<u>Check:</u>",eq("&sigma;<sub>cr</sub> = "+f("272140","2600")+" = 104.7 MPa &lt; 345 MPa"),"So elastic buckling governs and Euler's formula is valid.",eq("P<sub>allow</sub> = "+f("272.1","2")+" = 136.1 kN")],
["<div class='box'><b>Ans.</b> Allowable axial load = 136 kN.</div>"]];
const N=["A five metre hollow steel column is fixed at both ends. We need the safe load against buckling.",
"Find the area and the smaller second moment of area. A column bends about its weakest axis.",
"Fixed ends hold the column firmly, so the effective length is only half, two and a half metres.",
"Euler's formula gives a critical load of two hundred and seventy two kilonewtons.",
"The stress then is far below yield, so Euler is valid. Divide by the factor of safety, two.",
"The column can safely carry one hundred and thirty six kilonewtons."];
const T=["Welcome","Section","Effective length","Critical load","Check","Answer"];''',
 draw=r'''const b=st>=3?30*Math.sin(performance.now()/600):6;c.fillStyle=mute;c.fillRect(80,80,120,16);c.fillRect(80,416,120,16);
c.strokeStyle=wire;c.lineWidth=14;c.beginPath();for(let i=0;i<=60;i++){const u=i/60;c.lineTo(140+b*(1-Math.cos(2*Math.PI*u))/2,96+320*u)}c.stroke();Ar(140,25,140,78,red,4);Tx('P',150,45,red,16);Tx('L = 5 m',20,260);
c.fillStyle=wire;c.fillRect(300,200,160,80);c.clearRect(316,216,128,48);Tx('100 mm',355,305);Tx('50',465,245);
if(st>=2)Tx('KL = 2.5 m',300,340,good,15);if(st>=3)Tx('Pcr = 272.1 kN',300,370,red,15);if(st>=4)Tx('P allow = 136.1 kN',300,400,good,16)'''))
# ---------------- Q7
L.append(dict(folder='boiler-riveted-joint', q='Q7', h1='A boiler seam: plates and rivets sharing the pull',
 title='Hoop stress and rivet shear in a boiler butt joint',
 real='a boiler or pressure tank. Steam tries to tear it open along its length, and the riveted seam must hold.',
 hint='One 50 mm strip of the joint. The boiler plate pulls; two cover plates and one rivet in double shear hold.',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 7</div>","<u>Given:</u> t = 8 mm; two 8 mm cover plates; rivet d = 10 mm, pitch 50 mm; p = 1.35 MPa.","<u>Assumed from Fig. 7:</u> 0.75 m is the radius r."],
["<u>(a) Plate away from the seam:</u>",eq("&sigma;<sub>1</sub> = "+f("pr","t")+" = "+f("1.35 &times; 750","8")+" = 126.56 MPa",1)],
["Force carried by one 50 mm pitch:",eq("F = 126.56 &times; 50 &times; 8 = 50625 N",2)],
["<u>(b) Cover plate along a-a.</u> Two cover plates share F. Net width = 50 &minus; 10 = 40 mm.",eq("&sigma; = "+f("50625 / 2","40 &times; 8")+" = 79.1 MPa",3)],
["<u>(c) Rivet shear.</u> Each rivet is in double shear.",eq("&tau; = "+f("50625","2 &times; "+f("&pi;","4")+"(10)&sup2;")+" = 322.3 MPa",4)],
["<div class='box'><b>Ans.</b> (a) 126.6 MPa; (b) 79.1 MPa; (c) 322 MPa.</div>"]];
const N=["A boiler is joined by a butt joint with two cover plates and rivets. We need three stresses.",
"Away from the seam, the hoop stress is pressure times radius over thickness.",
"Look at just one strip, fifty millimetres long. It carries about fifty point six kilonewtons.",
"Two cover plates share this force. The rivet hole leaves only forty millimetres of width.",
"Each rivet is cut at two surfaces, so divide the force by two rivet areas.",
"Write all three answers with their units."];
const T=["Welcome","Hoop stress","Force per pitch","Cover plate","Rivet shear","Answer"];''',
 draw=r'''const g=4*Math.sin(performance.now()/300);c.fillStyle=wire;c.fillRect(30,230,226,40);c.fillRect(264,230,226,40);c.globalAlpha=.55;c.fillRect(120,188,280,40);c.fillRect(120,272,280,40);c.globalAlpha=1;
[200,320].forEach(x=>{c.fillStyle=ink;c.fillRect(x-9,180,18,140)});Ar(70,250,10-g,250,red,4);Ar(450,250,510+g,250,red,4);Tx('boiler plate 8 mm',30,360);Tx('cover plates 8 mm',190,170);Tx('rivet 10 mm (one per 50 mm)',150,345,mute);
if(st>=1)Tx('(a) hoop stress = 126.6 MPa',140,400,red,15);if(st>=2)Tx('F = 50.6 kN',210,120,red,15);if(st>=3)Tx('(b) cover plate = 79.1 MPa',140,430,good,15);
if(st>=4){Ln(175,229,225,229,red,4);Ln(175,271,225,271,red,4);Tx('(c) rivet shear = 322 MPa',140,460,red,15)}'''))
# ---------------- Q8
L.append(dict(folder='helical-spring', q='Q8', h1='A spring is a twisted rod wound into a coil',
 title='Number of turns, spring constant and torque of a helical spring',
 real='vehicle suspension springs and valve springs. Pushing the spring actually twists its wire.',
 hint='The spring compresses and returns.',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 8</div>","<u>Given:</u> d = 22.3 mm; D = 61.95 mm, R = 30.975 mm; &tau; = 15.5 kg/mm&sup2;; &delta; = 27 mm; G = 77 GPa = 7849 kg/mm&sup2;.","<u>Assumed:</u> total shear = torsional + direct shear."],
["<u>Solution:</u>",eq("&tau; = "+f("16PR","&pi;d&sup3;")+" (1 + "+f("d","4R")+")",1),eq("15.5 = P (0.014226)(1.1800)"),eq(TH+" P = 923.4 kg",2)],
["<u>(a) Number of turns:</u>",eq("&delta; = "+f("64PR&sup3;n","Gd<sup>4</sup>"),3),eq("n = "+f("27 &times; 7849 &times; 22.3<sup>4</sup>","64 &times; 923.4 &times; 30.975&sup3;")+" = 29.8 &asymp; 30")],
["<u>(b) Spring constant:</u>",eq("k = "+f("P","&delta;")+" = "+f("923.4","27")+" = 34.2 kg/mm (= 335.5 N/mm)",4)],
["<u>(c) Maximum torque:</u>",eq("T = PR = 923.4 &times; 30.975 = 28602 kg&middot;mm",5)],
["<div class='box'><b>Ans.</b> n &asymp; 30 turns; k = 34.2 kg/mm; T = 28600 kg&middot;mm.</div>"]];
const N=["A steel spring was tested. We know the stress and the deflection, and need the turns, stiffness and torque.",
"The wire feels twisting stress and also direct shear. Together they equal fifteen point five, which gives a load of about nine hundred and twenty three kilograms.",
"Put this load into the deflection formula. The spring needs about thirty turns.",
"The spring constant is load per unit deflection.",
"The torque on the wire is the load times the coil radius.",
"Keep the units in kilograms and millimetres, as the question asks."];
const T=["Welcome","Load","Turns","Spring constant","Torque","Answer"];''',
 draw=r'''const s=(1-Math.cos(performance.now()/600))/2,top=100+s*50;c.strokeStyle=wire;c.lineWidth=9;c.beginPath();for(let i=0;i<=600;i++){const u=i/600;c.lineTo(180+80*Math.sin(u*16*Math.PI),top+(420-top)*u)}c.stroke();
c.fillStyle=mute;c.fillRect(80,422,200,14);c.fillRect(100,top-16,160,12);Ar(180,35,180,top-20,red,4);Tx('P',192,55,red,16);Tx('D = 61.95 mm',125,465);
if(st>=1)Tx('P = 923.4 kg',320,180,red,16);if(st>=2)Tx('n = 30 turns',320,220,ink,16);if(st>=3)Tx('k = 34.2 kg/mm',320,260,good,16);if(st>=4)Tx('T = 28602 kg.mm',320,300,red,16)'''))
# ---------------- Q9
L.append(dict(folder='weld-defects', q='Q9', h1='What can go wrong inside a weld',
 title='Various possible defects in welds',
 real='steel bridges, roof trusses and boilers. A hidden weld fault can start a crack and fail the joint.',
 hint='A cross section of a butt weld. Each step shows one group of defects.',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 9</div>","A weld defect is an imperfection that reduces the strength or service life of a welded joint. Common defects are described below."],
["<u>1. Cracks:</u> the most serious defect. They occur in the weld or heat affected zone due to fast cooling, hydrogen or restraint. Remedy: preheating, slow cooling, low-hydrogen electrodes."],
["<u>2. Porosity:</u> gas holes trapped in the metal, caused by damp electrodes, dirty surfaces or poor shielding.","<u>3. Slag inclusion:</u> flux trapped between passes. Remedy: clean each pass thoroughly."],
["<u>4. Incomplete fusion:</u> weld metal does not bond with the parent metal, due to low heat or wrong electrode angle.","<u>5. Incomplete penetration:</u> the root is not filled, due to low current, high speed or narrow root gap."],
["<u>6. Undercut:</u> a groove melted at the weld toe, due to high current or long arc.","<u>7. Overlap:</u> weld metal rolls over the plate without fusing, due to slow travel."],
["<u>8. Others:</u> underfill, burn-through, spatter and distortion.","<u>Detection:</u> visual, dye penetrant, magnetic particle, ultrasonic and radiographic tests.","<div class='box'>Correct current, speed, clean surfaces and dry electrodes prevent most defects.</div>"]];
const N=["A weld joins two plates with molten metal. Several faults can occur, and each one has a cause and a cure.",
"Cracks are the most dangerous, because they can grow under load.",
"Porosity means trapped gas bubbles. Slag inclusion means trapped flux.",
"Incomplete fusion is a missing bond at the side. Incomplete penetration is an unfilled root.",
"Undercut is a groove at the edge. Overlap is extra metal lying on the plate without joining.",
"Also mention the other defects, the testing methods, and draw a small sketch of each."];
const T=["Welcome","Cracks","Porosity and slag","Fusion and penetration","Undercut and overlap","Others and tests"];''',
 draw=r'''const blink=.6+.4*Math.sin(performance.now()/250);
const poly=(p,col)=>{c.fillStyle=col;c.beginPath();p.forEach(q=>c.lineTo(q[0],q[1]));c.closePath();c.fill()};
poly([[30,220],[190,220],[245,330],[30,330]],mute);poly([[490,220],[330,220],[275,330],[490,330]],mute);
poly([[190,220],[220,195],[260,188],[300,195],[330,220],[275,330],[245,330]],wire);Tx('parent plate',60,355,mute);Tx('weld metal',225,170);
c.globalAlpha=blink;if(st==1){Ln(260,200,252,235,red,4);Ln(252,235,268,260,red,4);Tx('crack',300,160,red,16)}
if(st==2){[[240,230],[275,245],[255,275],[285,215]].forEach(([x,y])=>{c.fillStyle=ink;c.beginPath();c.arc(x,y,6,0,7);c.fill()});poly([[225,265],[245,285],[238,292]],red);Tx('porosity',300,160,red,16);Tx('slag',130,300,red,16)}
if(st==3){Ln(330,220,303,274,red,6);poly([[245,330],[275,330],[260,300]],red);Tx('lack of fusion',340,200,red,15);Tx('lack of penetration',190,385,red,15)}
if(st==4){poly([[180,220],[195,220],[194,240]],red);poly([[330,220],[370,212],[365,220]],red);Tx('undercut',110,200,red,16);Tx('overlap',370,200,red,16)}
c.globalAlpha=1;if(st==5)Tx('Tests: visual, dye, magnetic, ultrasonic, X-ray',60,430,good,14)'''))
# ---------------- Q10
L.append(dict(folder='resilience-yield-rod', q='Q10', h1='Stretch a steel rod up to yield',
 title='Yield strength, elongation and diameter from modulus of resilience',
 real='a tie rod or a reinforcing bar. Up to yield it springs back fully; resilience is the energy it can store that way.',
 hint='Left: the rod stretches and gets thinner (exaggerated). Right: the elastic stress-strain line.',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 10</div>","<u>Given:</u> d = 12 mm; U<sub>r</sub> = 0.441 N&middot;mm/mm&sup3;; gauge length = 80 mm; &nu; = 0.3.","<u>Assumed:</u> E = 200 GPa."],
["<u>Yield strength:</u>",eq("U<sub>r</sub> = "+f("&sigma;<sub>y</sub>&sup2;","2E"),1),eq("&sigma;<sub>y</sub> = &radic;(2 &times; 200000 &times; 0.441) = 420 MPa")],
["<u>Elongation:</u>",eq("&epsilon; = "+f("&sigma;<sub>y</sub>","E")+" = 0.0021",2),eq("&delta; = &epsilon;L = 0.0021 &times; 80 = 0.168 mm")],
["<u>Lateral strain:</u>",eq("&epsilon;' = &nu;&epsilon; = 0.3 &times; 0.0021 = 0.00063",3)],
["<u>Diameter at yield:</u>",eq("&Delta;d = 0.00063 &times; 12 = 0.00756 mm"),eq("d' = 12 &minus; 0.00756 = 11.992 mm")],
["<div class='box'><b>Ans.</b> &sigma;<sub>y</sub> = 420 MPa; &delta; = 0.168 mm; d' = 11.992 mm.</div>"]];
const N=["A mild steel rod is pulled. We know its modulus of resilience, the energy stored per unit volume up to yield.",
"That energy is the triangle under the stress strain line. It gives a yield strength of four hundred and twenty megapascals.",
"The strain is stress over modulus. On eighty millimetres the rod grows by zero point one six eight millimetres.",
"As it gets longer it gets thinner. Poisson's ratio gives the sideways strain.",
"So the diameter at yield is eleven point nine nine two millimetres.",
"Three answers: strength, elongation and diameter."];
const T=["Welcome","Yield strength","Elongation","Lateral strain","Diameter","Answer"];''',
 draw=r'''const s=(1-Math.cos(performance.now()/700))/2,h=260+s*30,w=50-s*10;c.fillStyle=wire;c.fillRect(110-w/2,100,w,h);Ar(110,100,110,45,red,4);Ar(110,100+h,110,155+h,red,4);Tx('P',122,60,red,16);Tx('d = 12 mm',60,490);
Ln(260,360,490,360,ink,2);Ln(260,360,260,120,ink,2);Tx('stress',265,115);Tx('strain',440,382);Ln(260,360,420,170,good,3);c.globalAlpha=.25;c.fillStyle=good;c.beginPath();c.moveTo(260,360);c.lineTo(420,170);c.lineTo(420,360);c.fill();c.globalAlpha=1;
c.fillStyle=red;c.beginPath();c.arc(260+160*s,360-190*s,6,0,7);c.fill();Tx('Ur = 0.441',335,330);if(st>=1)Tx('420 MPa',430,170,red,15);if(st>=2)Tx('elongation = 0.168 mm',260,420,good,15);if(st>=4)Tx('diameter = 11.992 mm',260,450,red,15)'''))
# ---------------- khata figures (drawn by the teacher inside the answer script)
def P(d): return '<path pathLength="1" d="%s"/>' % d
def Tt(x,y,s): return '<text x="%s" y="%s">%s</text>' % (x,y,s)
def FIG(title, body): return '<div><u>%s</u><svg class="khata" viewBox="0 0 320 120">%s</svg></div>' % (title, body)
def arrow(x,y0,y1):
    k = 5 if y1>y0 else -5
    return P('M%d %dV%dM%d %dL%d %dL%d %d' % (x,y0,y1,x-3,y1-k,x,y1,x+3,y1-k))
BM = ' '.join('L%.0f %.1f' % (20+x/10*46, 50-1.2*(3*x-x*x/10)) for x in range(41))
Q1FIG = {
 1: FIG('Free body diagram', P('M20 60H296')+''.join(arrow(20+i*23,35,59) for i in range(9))+P('M20 35H204')+arrow(296,20,59)+arrow(20,100,62)+arrow(204,100,62)+Tt(85,30,'20 kN/m')+Tt(268,15,'20 kN')+Tt(27,98,'30 kN')+Tt(211,98,'70 kN')+Tt(12,56,'A')+Tt(208,56,'B')+Tt(300,56,'C')+Tt(100,115,'4 m')+Tt(240,115,'2 m')),
 2: FIG('AFD (kN)', P('M20 60H296')+Tt(130,52,'N = 0')+Tt(17,76,'A')+Tt(201,76,'B')+Tt(293,76,'C')),
 3: FIG('SFD (kN)', P('M20 55H296')+P('M20 55V31L204 95V39H296V55')+Tt(24,28,'+30')+Tt(208,105,'-50')+Tt(240,34,'+20')+Tt(72,70,'x = 1.5 m')),
 4: FIG('BMD (kN.m)', P('M20 50H296')+P('M20 50 '+BM+' L296 50')+Tt(65,18,'+22.5')+Tt(210,108,'-40')+Tt(150,44,'x = 3 m')),
}
for k in L:
    if k['folder']=='beam-overhang-sfd-bmd':
        k['data'] += ''.join('\nSOL[%d].push(%r);' % (i,v) for i,v in Q1FIG.items())
# ---------------- Text-book problems (Pytel & Singer, 4th ed.), statements in our own words, figures redrawn
def lbl(items): return ''.join(Tt(*i) for i in items)
def bar(): return P('M50 48H110V72H50ZM110 40H200V80H110ZM200 44H280V76H200Z')
def H(x0,x1,y):
    k = 6 if x1>x0 else -6
    return P('M%d %dH%dM%d %dL%d %dL%d %d' % (x0,y,x1,x1-k,y-4,x1,y,x1-k,y+4))
def push(figs): return ''.join('\nSOL[%d].push(%r);' % (i,v) for i,v in figs.items())
CV = "const pl=(p,col,w)=>{for(let i=1;i<p.length;i++)Ln(p[i-1][0],p[i-1][1],p[i][0],p[i][1],col,w)};const g=3*Math.sin(performance.now()/300);\n"
def book(n, folder, title, hint, sol, figs, N, T, draw):
    L.append(dict(folder=folder, q='P%d' % n, tag='Pytel &amp; Singer, Problem %d' % n, h1=title, title=title, real='a tie, strut or truss member in a bridge or roof. The stress tells whether the part is safe.', hint=hint,
        data='const SOL=%r;\nconst N=%r;\nconst T=%r;' % (sol, N, T) + push(figs), draw=CV+draw))
B='<div class="box"><b>Ans.</b> %s</div>'
EQ=lambda t:'<div class="eq">%s</div>' % t
book(101,'p101-stepped-bar','Problem 101: a bar made of three metals','Each part of the bar carries a different force.',
 [["<div class='ttl'>Ans. to Problem 101</div>","<u>Given:</u> bronze 1.2 in&sup2;, aluminium 1.8 in&sup2;, steel 1.6 in&sup2;. Axial loads: 4000 lb left at the left end, 9000 lb and 2000 lb right at the two joints, 7000 lb left at the right end."],
  ["<u>Solution:</u> cut each part and balance the left piece.",EQ("P<sub>br</sub> = 4000 lb (T)")],
  [EQ("P<sub>al</sub> = 9000 &minus; 4000 = 5000 lb (C)"),EQ("P<sub>st</sub> = 7000 lb (C)")],
  [EQ("&sigma;<sub>br</sub> = 4000/1.2 = 3330 psi (T)"),EQ("&sigma;<sub>al</sub> = 5000/1.8 = 2780 psi (C)"),EQ("&sigma;<sub>st</sub> = 7000/1.6 = 4375 psi (C)")],
  [B % "3330 psi tension, 2780 psi compression, 4375 psi compression."]],
 {0:FIG('Loading (lb)',bar()+H(50,10,60)+H(110,145,60)+H(200,235,60)+H(315,280,60)+lbl([(8,45,'4000'),(115,35,'9000'),(205,35,'2000'),(283,45,'7000'),(65,95,'Br'),(145,95,'Al'),(232,95,'St')])),
  1:FIG('Free body: bronze',P('M80 48H180V72H80Z')+H(80,35,60)+H(180,230,60)+lbl([(35,45,'4000'),(190,45,'P br')])),
  2:FIG('Free body: aluminium cut',P('M60 48H120V72H60ZM120 40H180V80H120Z')+H(60,20,60)+H(120,160,60)+H(245,185,60)+lbl([(20,45,'4000'),(125,35,'9000'),(195,45,'P al')]))},
 ["A bar has bronze, aluminium and steel parts with loads along its axis. We need the stress in each.","Cut through the bronze. It must pull with four thousand pounds, so it is in tension.","The aluminium pushes with five thousand pounds and the steel with seven thousand.","Divide each force by its own area.","Always say tension or compression."],
 ["Welcome","Bronze force","Other forces","Stresses","Answer"],
 r'''c.fillStyle=wire;c.fillRect(70,225,110,40);c.fillRect(180,210,140,70);c.fillRect(320,218,130,54);Tx('bronze',95,310);Tx('aluminium',215,310);Tx('steel',365,310);
Ar(70,245,15-g,245,red,4);Ar(180,245,230+g,245,red,4);Ar(320,245,360+g,245,red,4);Ar(505,245,452+g,245,red,4);if(st>=3){Tx('3330 T',95,190,good,15);Tx('2780 C',220,190,red,15);Tx('4375 C',360,190,red,15)}''')
TR = P('M30 90H290M30 90L95 40H225L290 90M95 40V90M160 40V90M225 40V90M95 40L160 90L225 40')
book(102,'p102-truss-members','Problem 102: stress in two truss members','Find one force at a joint and one by a section cut.',
 [["<div class='ttl'>Ans. to Problem 102</div>","<u>Given:</u> span 4 &times; 4 = 16 m, height 3 m; 30 kN down at C, 70 kN down at G; each member 900 mm&sup2;. <u>To find:</u> stress in AC and BD."],
  ["<u>Reactions:</u> &Sigma;M<sub>H</sub> = 0:",EQ("A<sub>y</sub>(16) = 30(12) + 70(4) &rArr; A<sub>y</sub> = 40 kN, H<sub>y</sub> = 60 kN")],
  ["<u>Joint A:</u>",EQ("40 + (3/5)AB = 0 &rArr; AB = &minus;66.7 kN"),EQ("AC = &minus;(4/5)AB = 53.3 kN (T)")],
  ["<u>Section through BD, BE, CE</u>, &Sigma;M<sub>E</sub> = 0:",EQ("&minus;40(8) + 30(4) &minus; BD(3) = 0 &rArr; BD = &minus;66.7 kN (C)")],
  [EQ("&sigma;<sub>AC</sub> = 53300/900 = 59.3 MPa (T)"),EQ("&sigma;<sub>BD</sub> = 66700/900 = 74.1 MPa (C)"),B % "AC: 59.3 MPa tension; BD: 74.1 MPa compression."]],
 {0:FIG('Truss',TR+arrow(95,90,112)+arrow(225,90,112)+lbl([(18,100,'A'),(88,35,'B'),(100,102,'C'),(153,35,'D'),(163,102,'E'),(220,35,'F'),(232,102,'G'),(295,100,'H'),(62,115,'30 kN'),(235,115,'70 kN')])),
  2:FIG('Free body: joint A',H(90,190,80)+P('M90 80L154 32M154 32L142 34M154 32L150 43')+arrow(90,118,82)+lbl([(160,30,'AB'),(195,84,'AC'),(97,115,'40 kN')])),
  3:FIG('Free body: left of section',P('M40 90H105L105 40L40 90')+H(105,185,40)+H(105,185,90)+P('M105 40L150 74')+arrow(40,118,93)+arrow(105,90,115)+lbl([(190,44,'BD'),(152,72,'BE'),(190,94,'CE'),(46,115,'40'),(112,115,'30')]))},
 ["We need the stresses in members A C and B D of this truss.","Take moments about H. The left support carries forty kilonewtons.","At joint A, balance the vertical and then the horizontal forces.","Cut through three members and take moments about E. Only B D remains.","Divide each force by nine hundred square millimetres."],
 ["Welcome","Reactions","Joint A","Section cut","Stresses"],
 r'''const X=i=>60+i*100;pl([[X(0),300],[X(4),300],[X(3),210],[X(1),210],[X(0),300]],wire,6);[1,2,3].forEach(i=>Ln(X(i),210,X(i),300,wire,5));pl([[X(1),210],[X(2),300],[X(3),210]],wire,5);
Ar(X(1),305,X(1),360+g,red,4);Ar(X(3),305,X(3),360+g,red,4);Tx('30 kN',X(1)-20,385);Tx('70 kN',X(3)-20,385);'ABDFH'.split('').forEach((s,i)=>Tx(s,[50,150,252,352,468][i],[320,200,200,200,320][i]));if(st>=2)Ln(X(0),300,X(1),300,good,8);if(st>=3){Ln(X(1),210,X(2),210,red,8);Ln(215,180,235,340,mute,2)}if(st>=4){Tx('AC 59.3 MPa (T)',80,430,good,15);Tx('BD 74.1 MPa (C)',300,430,red,15)}''')
book(103,'p103-hanging-block','Problem 103: the largest safe weight on two bars','The weaker bar decides the safe load.',
 [["<div class='ttl'>Ans. to Problem 103</div>","<u>Given:</u> AB: 800 mm&sup2;, 110 MPa, at 40&deg; to horizontal; AC: 400 mm&sup2;, 120 MPa, at 60&deg;. <u>To find:</u> safe W."],
  ["<u>Joint A:</u>",EQ("P<sub>AC</sub> cos60&deg; = P<sub>AB</sub> cos40&deg;"),EQ("P<sub>AC</sub> sin60&deg; + P<sub>AB</sub> sin40&deg; = W")],
  [EQ("P<sub>AB</sub> = 0.508W, P<sub>AC</sub> = 0.778W")],
  [EQ("AB: 0.508W = 110 &times; 800 &rArr; W = 173 kN"),EQ("AC: 0.778W = 120 &times; 400 &rArr; W = 61.7 kN")],
  ["The smaller value governs.",B % "Maximum safe W = 61.7 kN (AC controls)."]],
 {0:FIG('Arrangement',P('M50 15H270M60 15L150 80L210 15M150 80V92M130 92H170V115H130Z')+lbl([(48,12,'B'),(215,30,'C'),(135,72,'A'),(145,108,'W'),(105,78,'40&#176;'),(175,78,'60&#176;')])),
  1:FIG('Free body: joint A',P('M160 75L95 22M95 22L99 34M95 22L108 24M160 75L200 14M200 14L188 21M200 14L199 28')+arrow(160,75,115)+P('M90 75H230')+lbl([(70,22,'P AB'),(206,18,'P AC'),(168,112,'W'),(115,70,'40&#176;'),(182,70,'60&#176;')]))},
 ["A block hangs from two bars. We want the heaviest block that is safe.","Balance joint A horizontally and vertically.","Solving gives each bar force as a part of W.","Find the weight each bar allows.","Choose the smaller one, sixty one point seven kilonewtons."],
 ["Welcome","Equilibrium","Bar forces","Limits","Answer"],
 r'''Ln(60,130,460,130,ink,6);Ln(90,130,270,281,wire,9);Ln(270,281,357,130,wire,5);Ln(270,281,270,350,ink,2);c.fillStyle=mute;c.fillRect(230,350+g,80,55);Tx('W',262,383+g);Tx('B  800 mm2',60,115);Tx('C  400 mm2',340,115);Tx('A',245,295);
if(st>=2){Tx('0.508 W',110,230,good,15);Tx('0.778 W',335,215,red,15)}if(st>=4)Tx('safe W = 61.7 kN',190,460,red,17)''')
# ---------------- khata figures for AMIE Q2 to Q10
def G(t, body): return '<g transform="%s">%s</g>' % (t, body)
SQ = P('M-25 -25H25V25H-25Z')
SH = arrow(32,-20,20)+arrow(-32,20,-20)+H(20,-20,-32)+H(-20,20,32)
def box(x,a,extra=''): return G('translate(%d 60) rotate(%s)'%(x,a), SQ+extra)
Sx_t = H(38,68,0)+H(-38,-68,0)
Sy_c = arrow(0,-58,-28)+arrow(0,58,28)
ALL_C = H(65,38,0)+H(-65,-38,0)+Sy_c
WELD = 'M20 40H130L150 90H20ZM300 40H190L170 90H300M130 40Q160 15 190 40M150 90H170'
CUP = lambda x: P('M%d 30V100H%dV30'%(x,x+60))
K = {
'principal-stress': {
 0: FIG('Given element (MPa)', box(160,0,Sx_t+Sy_c+SH)+lbl([(232,64,'80'),(168,12,'120'),(196,35,'40')])),
 3: FIG('(a) Principal element', box(160,10.9,Sx_t+Sy_c)+lbl([(232,85,'87.7'),(175,12,'127.7'),(20,100,'10.9&#176; clockwise')])),
 4: FIG('(b) Maximum shear element', box(160,-34.1,ALL_C+SH)+lbl([(240,30,'20'),(232,105,'107.7'),(12,112,'34.1&#176; anticlockwise')]))},
'cantilever-elastic-curve': {
 1: FIG('Free body of length x', P('M60 55H200V68H60Z')+arrow(60,10,54)+P('M52 42C25 50 25 80 52 88M52 88L42 90M52 88L46 79')+P('M212 42C232 50 232 80 212 88M212 88L222 90M212 88L219 79')+arrow(200,30,54)+lbl([(68,16,'10 kN'),(6,104,'10 kN.m'),(206,28,'V'),(234,68,'M'),(125,85,'x')])),
 2: FIG('BMD (kN.m)', P('M40 30H280')+P('M40 30V50L280 110V30')+lbl([(16,55,'-10'),(284,112,'-40'),(36,22,'A'),(276,22,'B')])),
 5: FIG('Elastic curve', P('M40 40H280M280 15V70')+P('M40 90Q150 40 280 40')+lbl([(12,104,'10.38 mm down'),(120,28,'slope at A = 0.00577 rad'),(36,32,'A')]))},
'box-beam-bending': {
 1: FIG('Cross section (mm)', P('M110 8H190V112H110ZM118 17H182V103H118Z')+P('M80 60H220')+lbl([(224,63,'N.A.'),(84,14,'width 200'),(80,30,'300'),(146,28,'A'),(146,101,'B')])),
 3: FIG('Stress distribution (MPa)', P('M160 8V112')+P('M110 8H160L210 112H160')+P('M90 60H230')+lbl([(70,14,'12.41 (C)'),(214,114,'12.41 (T)'),(234,63,'N.A.')])),
 5: FIG('Volume elements', P('M60 40H100V80H60ZM220 40H260V80H220Z')+H(20,58,60)+H(140,102,60)+H(218,180,60)+H(262,300,60)+lbl([(75,64,'A'),(235,64,'B'),(45,105,'12.41 MPa (C)'),(205,105,'10.34 MPa (T)')]))},
't-beam-glue-shear': {
 1: FIG('Loading and SFD (kN)', P('M30 30H290M160 14H290')+''.join(arrow(x,14,29) for x in range(160,291,26))+arrow(30,58,33)+arrow(290,58,33)+P('M30 85H290')+P('M30 85V72H160L290 112V85')+lbl([(36,52,'6.5'),(258,52,'19.5'),(200,11,'6.5 kN/m'),(34,68,'+6.5'),(252,116,'-19.5')])),
 2: FIG('T section (mm)', P('M110 20H210V40H170V110H150V40H110Z')+P('M80 50H240')+lbl([(244,53,'N.A.'),(148,14,'150'),(214,34,'30'),(176,85,'150'),(84,85,'y = 120'),(214,44,'glue')]))},
'column-buckling': {
 2: FIG('Buckled shape', P('M135 12H185M135 108H185')+P('M160 12C160 35 195 40 195 60C195 80 160 85 160 108')+arrow(120,12,40)+lbl([(104,30,'P'),(200,64,'KL = 2.5 m'),(40,64,'L = 5 m')])),
 1: FIG('Section (mm)', P('M100 30H220V90H100ZM112 42H208V78H112Z')+lbl([(148,22,'100'),(228,64,'50'),(130,106,'wall = 10')]))},
'boiler-riveted-joint': {
 2: FIG('One 50 mm strip', P('M90 40H230V80H90Z')+H(90,30,60)+H(230,290,60)+lbl([(22,50,'F'),(292,50,'F'),(130,30,'F = 50.6 kN'),(150,64,'50')])),
 4: FIG('Rivet in double shear', P('M145 20H175V100H145Z')+H(175,250,60)+H(145,80,38)+H(145,80,82)+lbl([(255,63,'F'),(55,36,'F/2'),(55,88,'F/2')]))},
'helical-spring': {
 0: FIG('Spring', P('M130 15H190M160 25L200 35L120 50L200 65L120 80L200 95L160 105M130 112H190')+arrow(100,10,50)+lbl([(84,30,'P'),(206,65,'D = 61.95 mm')])),
 4: FIG('Free body of cut wire', P('M120 60m-18 0a18 18 0 1 0 36 0a18 18 0 1 0 -36 0')+P('M120 60H220')+arrow(220,15,58)+arrow(120,108,62)+P('M95 45C80 60 85 82 105 88M105 88L94 90M105 88L99 79')+lbl([(228,28,'P'),(130,106,'P'),(68,70,'T'),(160,54,'R')]))},
'weld-defects': {
 1: FIG('Crack', P(WELD)+P('M160 30L152 50L166 66L158 84')+lbl([(195,62,'crack')])),
 2: FIG('Porosity and slag', P(WELD)+P('M150 50a5 5 0 1 0 1 0M170 68a4 4 0 1 0 1 0M162 42a3 3 0 1 0 1 0')+P('M140 66L152 80L146 84Z')+lbl([(180,110,'holes: porosity'),(40,110,'triangle: slag')])),
 3: FIG('Incomplete fusion and penetration', P(WELD)+P('M184 45L172 76')+P('M152 90L160 74L168 90')+lbl([(195,62,'no fusion'),(120,110,'root not filled')])),
 4: FIG('Undercut and overlap', P('M20 60H110Q122 85 130 60Q165 25 200 55Q225 70 185 60H300M20 100H300')+lbl([(95,40,'undercut'),(210,45,'overlap')]))},
'resilience-yield-rod': {
 1: FIG('Stress-strain diagram', P('M60 10V100H280')+P('M60 100L200 30')+P('M200 30V100M200 30H60')+lbl([(20,34,'420'),(180,115,'0.0021'),(130,88,'Ur = 0.441'),(284,104,'strain'),(10,12,'MPa')])),
 4: FIG('Rod before and at yield', P('M80 35H200V85H80Z')+P('M80 40H225V80H80')+H(80,40,60)+H(225,275,60)+lbl([(280,64,'P'),(30,52,'P'),(110,28,'80 mm, d = 12'),(95,105,'80.168 mm, d = 11.992')]))},
}
for k in L:
    if k['folder'] in K:
        k['data'] += push(K[k['folder']])
PTR={
'p101-stepped-bar':r'''return [[[0,[125,245],"bronze"]],[[0,[30,245],"4000 lb"]],[[0,[250,245],"aluminium"]],[[0,[385,245],"force / area"]],[[0,[250,190],"answers"]]][st]''',
'p102-truss-members':r'''return [[[0,[110,300],"AC"],[.5,[210,210],"BD"]],[[0,[60,300],"40 kN"]],[[0,[60,300],"joint A"]],[[0,[260,300],"moments about E"]],[[0,[210,430],"answers"]]][st]''',
'p103-hanging-block':r'''return [[[0,[270,378],"block W"]],[[0,[270,281],"joint A"]],[[0,[180,205],"AB"],[.5,[315,205],"AC"]],[[0,[315,205],"AC controls"]],[[0,[270,460],"answer"]]][st]''',
'beam-overhang-sfd-bmd':r'''return [[[0,[X(0),97],"A: hinge"],[.5,[X(4),97],"B: roller"]],[[0,[X(0),125],"R_A = 30 kN"],[.6,[X(4),125],"R_B = 70 kN"]],[[0,[260,170],"N = 0"]],[[0,[X(0),214],"+30"],[.4,[X(4),310],"-50"],[.75,[X(5),226],"+20"]],[[0,[X(1.5),364],"max +22.5"],[.5,[X(4),464],"-40 at B"],[.85,[X(6),400],"zero at C"]],[[0,[X(4),464],"largest moment"]]][st]''',
'principal-stress':r'''return [[[0,[260,210],"the element"]],[[0,[260,430],"average = -20"]],[[0,[350,210],"principal faces"]],[[0,[260,400],"-10.9 deg"],[.6,[260,480],"shear = 0"]],[[0,[260,400],"34.1 deg"],[.5,[260,480],"maximum shear"]],[[0,[260,210],"sketch both"]]][st]''',
'cantilever-elastic-curve':r'''return [[[0,[80,200],"free end A"]],[[0,[260,440],"moment is negative"]],[[0,[260,200],"elastic curve"]],[[0,[440,200],"fixed: no slope, no sag"]],[[0,[80,295],"10.38 mm down"]],[[0,[260,340],"answer"]]][st]''',
'box-beam-bending':r'''return [[[0,[140,110],"A"],[.6,[140,330],"B"]],[[0,[140,230],"rectangle minus hole"]],[[0,[370,170],"stress grows with y"]],[[0,[320,110],"top: compression"]],[[0,[411,330],"bottom: tension"]],[[0,[140,450],"element A"],[.5,[350,450],"element B"]]][st]''',
't-beam-glue-shear':r'''return [[[0,[260,280],"glue seam"]],[[0,[460,125],"V max = 19.5 kN"]],[[0,[260,320],"neutral axis"]],[[0,[260,380],"web"],[.5,[200,260],"flange"]],[[0,[200,260],"area for Q"],[.6,[260,280],"4.88 MPa"]],[[0,[260,280],"answer"]]][st]''',
'column-buckling':r'''return [[[0,[140,96],"fixed end"]],[[0,[380,240],"weak axis"]],[[0,[140,256],"KL = L/2"]],[[0,[370,370],"Euler load"]],[[0,[390,400],"divide by 2"]],[[0,[390,400],"136 kN"]]][st]''',
'boiler-riveted-joint':r'''return [[[0,[200,250],"rivet"]],[[0,[60,250],"plate pulls"]],[[0,[480,250],"one 50 mm strip"]],[[0,[260,208],"cover plate"]],[[0,[200,229],"shear face 1"],[.5,[200,271],"shear face 2"]],[[0,[260,430],"answers"]]][st]''',
'helical-spring':r'''return [[[0,[180,260],"the coil"]],[[0,[370,180],"load"]],[[0,[370,220],"turns"]],[[0,[370,260],"stiffness"]],[[0,[370,300],"torque"]],[[0,[180,260],"answer"]]][st]''',
'weld-defects':r'''return [[[0,[260,230],"butt weld"]],[[0,[260,240],"crack"]],[[0,[270,250],"gas holes"],[.5,[236,282],"slag"]],[[0,[316,250],"no bond"],[.5,[260,320],"root not filled"]],[[0,[192,228],"undercut"],[.5,[355,214],"overlap"]],[[0,[260,230],"sketch these"]]][st]''',
'resilience-yield-rod':r'''return [[[0,[110,230],"the rod"]],[[0,[420,170],"yield point"]],[[0,[110,380],"gets longer"]],[[0,[110,230],"gets thinner"]],[[0,[110,230],"11.992 mm"]],[[0,[420,170],"answers"]]][st]'''}
# register pointer targets permanently in add_ui.py
p=os.path.join(ROOT,'tools','add_ui.py'); s=open(p).read()
import re
block="# SOM-PTRS\nPTRS.update(%r)\n" % PTR
s=re.sub(r"# SOM-PTRS\nPTRS\.update\(.*\n",'',s)
s=s.replace("START, END = '<!--ui-start-->'", block+"START, END = '<!--ui-start-->'",1); open(p,'w').write(s)
for k in L:
    h=TPL.replace('../../../subjects/math1/index.html','../../../subjects/som/index.html').replace('&larr; Mathematics-I lessons','&larr; Strength of Materials lessons')
    tag=k.get('tag') or 'AMIE Oct 2024 '+k['q']
    for a,b in dict(TITLE=k['title'],META=k['title']+'. '+tag,TAGMARKS=tag+('' if k.get('tag') else ' &middot; 12.5 marks'),TOPLINE='Strength of Materials &middot; '+tag,H1=k['h1'],REAL=k['real'],HINT=k['hint'],ARIA=k['title'],DATA=k['data'],DRAW='function draw(){'+HEAD+k['draw']+'}\n').items():
        h=h.replace('{{%s}}'%a,b)
    assert '{{' not in h
    d=os.path.join(ROOT,'lessons','som',k['folder']); os.makedirs(d,exist_ok=True); open(os.path.join(d,'lesson.html'),'w').write(h)
    add_ui.patch(k['folder'],PTR[k['folder']],'som')
