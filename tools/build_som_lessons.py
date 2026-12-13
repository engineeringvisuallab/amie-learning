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
PTR={
'beam-overhang-sfd-bmd':r'''return [[[0,[X(0),97],"A: hinge"],[.5,[X(4),97],"B: roller"]],[[0,[X(0),125],"R_A = 30 kN"],[.6,[X(4),125],"R_B = 70 kN"]],[[0,[260,170],"N = 0"]],[[0,[X(0),214],"+30"],[.4,[X(4),310],"-50"],[.75,[X(5),226],"+20"]],[[0,[X(1.5),364],"max +22.5"],[.5,[X(4),464],"-40 at B"],[.85,[X(6),400],"zero at C"]],[[0,[X(4),464],"largest moment"]]][st]''',
'principal-stress':r'''return [[[0,[260,210],"the element"]],[[0,[260,430],"average = -20"]],[[0,[350,210],"principal faces"]],[[0,[260,400],"-10.9 deg"],[.6,[260,480],"shear = 0"]],[[0,[260,400],"34.1 deg"],[.5,[260,480],"maximum shear"]],[[0,[260,210],"sketch both"]]][st]'''}
# register pointer targets permanently in add_ui.py
p=os.path.join(ROOT,'tools','add_ui.py'); s=open(p).read()
if "# SOM-PTRS" not in s:
    block="# SOM-PTRS\nPTRS.update(%r)\n" % PTR
    s=s.replace("START, END = '<!--ui-start-->'", block+"START, END = '<!--ui-start-->'",1); open(p,'w').write(s)
for k in L:
    h=TPL.replace('../../../subjects/math1/index.html','../../../subjects/som/index.html').replace('&larr; Mathematics-I lessons','&larr; Strength of Materials lessons')
    tag='AMIE Oct 2024 '+k['q']
    for a,b in dict(TITLE=k['title'],META=k['title']+'. '+tag,TAGMARKS=tag+' &middot; 12.5 marks',TOPLINE='Strength of Materials &middot; '+tag,H1=k['h1'],REAL=k['real'],HINT=k['hint'],ARIA=k['title'],DATA=k['data'],DRAW='function draw(){'+HEAD+k['draw']+'}\n').items():
        h=h.replace('{{%s}}'%a,b)
    assert '{{' not in h
    d=os.path.join(ROOT,'lessons','som',k['folder']); os.makedirs(d,exist_ok=True); open(os.path.join(d,'lesson.html'),'w').write(h)
    add_ui.patch(k['folder'],PTR[k['folder']],'som')
