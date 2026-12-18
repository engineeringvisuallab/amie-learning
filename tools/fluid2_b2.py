from fluid2_common import lesson, P

# ============================================================ Q1(a)  Pascal's law
lesson(folder='pascal-wedge', tag='AMIE 2026 Q1(a)', marks=6, topic='Fluid properties & flow types',
 title="Pressure at a point is the same in all directions (Pascal's law): voice lesson with BUET-pattern solution",
 meta="Interactive 2D lesson: take a tiny wedge of fluid at rest, balance the forces in x and y, and shrink it to a point to show that p_x = p_y = p_s whatever the angle. Based on AMIE Basic Fluid Mechanics 2026 Q1(a).",
 h1="Why a point in still water feels the same pressure from every side",
 real="a diver at any depth. Turn your body in any direction and the water presses on you with the same pressure at that depth. This is why a pressure gauge needs no pointing, and why a hydraulic jack can push with one pressure through a pipe bent in any shape.",
 hint="The wedge keeps changing its angle. Red, blue and green arrows are the pressures on its three faces. In the last steps it shrinks to a point.",
 aria='A small right-angled wedge of fluid with pressure arrows on three faces and its weight',
 card='A tiny wedge of fluid at rest: pressure is equal in all directions',
 data=r'''const DS=150,CX=170,CY=300;
const wd=(th,sc)=>{const ds=DS*sc,dx=ds*Math.cos(th),dy=ds*Math.sin(th);return{V:[CX,CY-dy],B:[CX+dx,CY],dx,dy,ds}};
const SOL=[
["<div class='ttl'>Ans. to the Q. No. 1(a)</div>","<u>To show:</u> in a fluid at rest, the pressure at a point has the same magnitude in all directions.","<u>Method:</u> take a small wedge (triangular prism) of fluid, ABC, of width dz perpendicular to the paper, with sides dx, dy, ds and angle &theta; at B. Let the pressures on the vertical face, the horizontal face and the inclined face be p<sub>x</sub>, p<sub>y</sub> and p<sub>s</sub>. The fluid is at rest, so there is no shear force: every pressure force acts normal to its face."],
["<u>Forces on the wedge</u> (fluid at rest, so &Sigma;F<sub>x</sub> = 0 and &Sigma;F<sub>y</sub> = 0):","Vertical face: p<sub>x</sub> dy dz &nbsp;(towards +x)","Horizontal face: p<sub>y</sub> dx dz &nbsp;(upwards)","Inclined face: p<sub>s</sub> ds dz, normal to it, with components p<sub>s</sub> ds dz sin&theta; (towards &minus;x) and p<sub>s</sub> ds dz cos&theta; (downwards)","Weight: W = &gamma; &times; (&frac12; dx dy dz) downwards"],
["<u>Along x:</u>",eq("p<sub>x</sub> dy dz &minus; p<sub>s</sub> ds dz sin&theta; = 0",1),"From the geometry, ds sin&theta; = dy. Therefore",eq("p<sub>x</sub> dy dz = p<sub>s</sub> dy dz &nbsp;"+IM+"&nbsp; <b>p<sub>x</sub> = p<sub>s</sub></b>",2)],
["<u>Along y:</u>",eq("p<sub>y</sub> dx dz &minus; p<sub>s</sub> ds dz cos&theta; &minus; &gamma; "+f("dx dy dz","2")+" = 0",3),"Since ds cos&theta; = dx, divide (3) by dx dz:",eq("p<sub>y</sub> &minus; p<sub>s</sub> = "+f("&gamma; dy","2"),4)],
["Now shrink the wedge to a point, dy &rarr; 0. The right side of (4) goes to zero, because the weight is of third order in size while the surface forces are of second order. So",eq("p<sub>y</sub> = p<sub>s</sub>",5),"From (2) and (5),",eq("<b>p<sub>x</sub> = p<sub>y</sub> = p<sub>s</sub></b>",6)],
["Since &theta; was chosen arbitrarily, p<sub>s</sub> is the pressure on a face of any inclination.","<div class='box'><b>Hence proved:</b> the pressure at a point in a static fluid has the same magnitude in all directions.</div>",TH+" pressure is a scalar quantity at a point: it has a size but no direction of its own."]];
const N=[
"Welcome. The claim is surprising: at one point in still water, the pressure is the same in every direction. How can we prove it? We cut out a very small wedge of water, shaped like a slice of cake, with one vertical face, one horizontal face, and one slanted face. The water is at rest, so there are no sliding forces. Each face feels only a push at right angles to it. The three red, blue, and green arrows show these pushes. The angle theta is allowed to change, as you can see, so our proof must work for any angle.",
"Step one. List the forces on the wedge. On the vertical face, pressure p x times the area dy times dz pushes to the right. On the horizontal face, p y times dx times dz pushes up. On the slanted face, p s times its area, ds times dz, pushes in and downwards, at right angles to the face. Finally, the weight of the water in the wedge pulls down. The wedge is at rest, so all forces cancel in both directions.",
"Step two. Balance the forces sideways. The pressure on the vertical face pushes right. The slanted face pushes left with the horizontal part of its force, p s ds dz sine theta. Now look at the shape: ds times sine theta is exactly dy. So the two forces have the same area, and p x equals p s.",
"Step three. Balance up and down. The bottom face pushes up. The slanted face pushes down with p s ds dz cosine theta, and the weight also pulls down. Here ds times cosine theta is exactly dx. Cancel dx dz everywhere, and we get p y minus p s equals gamma dy over two. The difference between p y and p s is due only to the weight of the water.",
"Step four. Now shrink the wedge to a point, as the animation shows. The weight depends on the volume, which falls with size cubed. The pressure forces depend on area, which falls only with size squared. So the weight becomes negligible, dy goes to zero, and p y equals p s. Together with step two, p x equals p y equals p s.",
"Step five. The angle theta was arbitrary, so p s is the pressure on any slanted face. This proves that the pressure at a point in a fluid at rest is the same in all directions. This is why pressure is called a scalar quantity: it has a value at the point, but no direction of its own."];
const T=["Welcome: a tiny wedge of water","Part 1: the forces on the wedge","Part 2: balance along x","Part 3: balance along y","Part 4: shrink the wedge to a point","Part 5: conclude"];''',
 draw=r'''const th=st<4?.62+.3*Math.sin(t*.9):.62,sc=st>=4?.15+.85*(.5+.5*Math.cos(t*1.1)):1,w=wd(th,sc),V=w.V,B=w.B,O=[CX,CY];
Poly([O,V,B],'rgba(70,140,210,.35)',ink,3);
Tx('A',O[0]-16,O[1]+16,ink,13,true);Tx('C',V[0]-18,V[1]-4,ink,13,true);Tx('B',B[0]+8,B[1]+16,ink,13,true);
const sn=Math.sin(th),cs=Math.cos(th),mid=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2],mV=mid(O,V),mB=mid(O,B),mH=mid(V,B);
const AL=34,ct=st===2?.35:1,cy=st===3?.35:1;
c.globalAlpha=1;
if(st>=1){c.globalAlpha=(st===3?.35:1);for(let k=1;k<=3;k++){const q=O[1]-w.dy*k/4;Ar(O[0]-AL,q,O[0]-2,q,red,2.5)}c.globalAlpha=1;
 c.globalAlpha=(st===2?.35:1);for(let k=1;k<=3;k++){const q=O[0]+w.dx*k/4;Ar(q,O[1]+AL,q,O[1]+2,wl,2.5)}c.globalAlpha=1;
 for(let k=1;k<=3;k++){const px=V[0]+(B[0]-V[0])*k/4,py=V[1]+(B[1]-V[1])*k/4;Ar(px+sn*AL,py-cs*AL,px+sn*3,py-cs*3,good,2.5)}
 Ar((O[0]+V[0]+B[0])/3,(O[1]+V[1]+B[1])/3,(O[0]+V[0]+B[0])/3,(O[1]+V[1]+B[1])/3+30*sc+6,ink,3);
 Tx('p_x',O[0]-70,mV[1],red,14,true);Tx('p_y',mB[0]-10,O[1]+58,wl,14,true);Tx('p_s',mH[0]+30,mH[1]-34,good,14,true);Tx('W',(O[0]+V[0]+B[0])/3+8,(O[1]+V[1]+B[1])/3+36*sc,ink,12,true)}
Tx('\u03b8',B[0]-38,B[1]-6,ink,14,true);
Cap(['','forces: p_x dy dz, p_y dx dz, p_s ds dz, weight','x: p_x dy = p_s ds sin\u03b8, and ds sin\u03b8 = dy','y: p_y dx \u2212 p_s ds cos\u03b8 \u2212 weight = 0','weight \u221d size\u00b3, pressure forces \u221d size\u00b2','p_x = p_y = p_s for every angle'][st]);
if(st>=2)Tx('x:  p_x dy dz = p_s ds sin\u03b8 dz  \u21d2  p_x = p_s',24,64,red,13,true);
if(st>=3)Tx('y:  p_y \u2212 p_s = \u03b3 dy / 2',24,88,wl,13,true);
if(st>=4)Tx('dy \u2192 0:  p_y = p_s',24,112,good,13,true);
if(st>=5)Tx('p_x = p_y = p_s',300,260,ink,18,true);
if(st===4)Tx('size: '+Math.round(sc*100)+'%    weight \u221d size\u00b3 = '+(sc*sc*sc).toFixed(3),280,400,mute,12,true);
''')
P['pascal-wedge'] = r'''
const w=wd(.62,1);
return [
[[0,[CX,CY],"a tiny wedge of still water"],[.5,w.V,"vertical face"],[.8,w.B,"horizontal face; and a slanted face"]],
[[0,[CX-30,CY-w.dy/2],"p_x on the vertical face"],[.35,[CX+w.dx/2,CY+30],"p_y on the horizontal face"],[.7,[CX+w.dx/2+20,CY-w.dy/2-20],"p_s on the slanted face"]],
[[0,[CX-30,CY-w.dy/2],"push to the right"],[.5,[CX+w.dx/2+20,CY-w.dy/2-20],"horizontal part of the slanted push"],[.85,[24,64],"p_x = p_s"]],
[[0,[CX+w.dx/2,CY+30],"push up"],[.4,[CX+w.dx/3,CY-w.dy/3+30],"weight pulls down"],[.8,[24,88],"p_y \u2212 p_s = \u03b3 dy/2"]],
[[0,[CX+20,CY-20],"the wedge shrinks to a point"],[.6,[24,112],"weight vanishes: p_y = p_s"]],
[[0,[300,260],"the same in all directions"]]][st]'''

# ============================================================ Q1(b)  definitions
lesson(folder='flow-types-definitions', tag='AMIE 2026 Q1(b)', marks=6, topic='Fluid properties & flow types',
 title='Ideal fluid, steady, uniform and turbulent flow: voice lesson with BUET-pattern answer',
 meta='Interactive 2D lesson: four animated panels define and explain an ideal fluid, steady flow, uniform flow and turbulent flow with examples. Based on AMIE Basic Fluid Mechanics 2026 Q1(b).',
 h1='Four words every fluid mechanics answer uses',
 real="every pipe, river and pump. Before any calculation, the engineer decides: is the fluid ideal or real, is the flow steady or changing, uniform or changing along the way, smooth or turbulent. Each choice makes the mathematics simpler or harder.",
 hint="Four panels: each one shows the idea with a small animation. The panel being explained is bright.",
 aria='Four panels showing velocity profiles of ideal and real fluid, steady and unsteady velocity records, uniform and non-uniform pipes, and laminar and turbulent paths',
 card='Ideal, steady, uniform and turbulent flow in four animated panels',
 data=r'''const PW=250,PH=215,PO=[[10,30],[262,30],[10,270],[262,270]];
const SOL=[
["<div class='ttl'>Ans. to the Q. No. 1(b)</div>","<u>To define and explain:</u> (i) ideal fluid, (ii) steady flow, (iii) uniform flow, (iv) turbulent flow."],
["<u>(i) Ideal fluid:</u> a fluid which has <b>no viscosity</b> and is <b>incompressible</b>. There is no shear stress and no friction between layers or at the wall, so the velocity across a pipe is the same everywhere (flat profile). It is an imaginary fluid used to simplify theory (for example in Bernoulli's equation). Real fluids such as water are viscous: the velocity is zero at the wall (no-slip condition)."],
["<u>(ii) Steady flow:</u> the flow in which the fluid properties (velocity, pressure, density) at a point <b>do not change with time</b>.",eq(f("&part;v","&part;t")+" = 0,  "+f("&part;p","&part;t")+" = 0,  "+f("&part;&rho;","&part;t")+" = 0",1),"Example: water flowing from a tank at constant head. If they change with time, the flow is <b>unsteady</b> (a pump starting up, a tide)."],
["<u>(iii) Uniform flow:</u> the flow in which the velocity is the <b>same at every point at a given instant</b>, that is, it does not change with distance along the flow.",eq(f("&part;v","&part;s")+" = 0",2),"Example: steady flow in a pipe of constant diameter. If the velocity changes along the flow, it is <b>non-uniform</b> (flow through a converging nozzle)."],
["<u>(iv) Turbulent flow:</u> the flow in which the fluid particles move in an <b>irregular, zig-zag path</b>, with continual mixing and eddies, instead of in smooth layers. In a pipe this happens when the Reynolds number is large:",eq("Re = "+f("&rho; v D","&mu;")+" &gt; 4000",3),"In contrast, laminar flow (Re &lt; 2000) moves in smooth parallel layers. Example: water from a fully opened tap, flow in rivers and in water mains."],
["<u>Combined:</u> A flow may belong to more than one class, for example the flow in a pipe of constant diameter at constant discharge is steady and uniform, and usually turbulent.","<div class='box'><b>Summary:</b> ideal = no viscosity; steady = no change with time; uniform = no change with place; turbulent = irregular mixing motion.</div>"]];
const N=[
"Welcome. Four words appear again and again in fluid mechanics: ideal fluid, steady flow, uniform flow, and turbulent flow. Each panel on the left shows one of them. We will define each word, explain it in simple language, and give an example, exactly as you should write it in the exam.",
"Number one, ideal fluid. An ideal fluid has no viscosity, and cannot be compressed. With no viscosity there is no friction, so the water slides over the wall of the pipe, and all the water moves at the same speed, the flat line in the top-left panel. A real fluid sticks to the wall, so the speed is zero at the wall and largest at the middle, a curved profile. The ideal fluid does not exist, but it makes theory much simpler.",
"Number two, steady flow. Choose one point in the flow, and watch the speed there as time passes. In steady flow, the record is flat: the speed, the pressure, and the density at that point do not change with time. In unsteady flow, the record moves up and down. Water running out of a tank kept at constant level is steady; the tide in a river is unsteady.",
"Number three, uniform flow. Now freeze time, and compare the speed at different places along the flow. In uniform flow, the speed is the same everywhere, as in a pipe of constant diameter. In a converging pipe, the arrows get longer as the pipe narrows: this is non-uniform flow. Steady and uniform are different things: one is about time, the other is about position.",
"Number four, turbulent flow. In smooth, or laminar, flow the water moves in neat parallel layers. In turbulent flow, the particles move in an irregular zig-zag way, mixing and making eddies. In a pipe, this occurs when the Reynolds number, rho v D over mu, is bigger than about four thousand. The water from a fully open tap, and the flow in a river, are turbulent.",
"To sum up. Ideal means no viscosity. Steady means no change with time. Uniform means no change with place. Turbulent means irregular mixing motion. One flow can be several of these at once: water in a long pipe of constant diameter at constant discharge is steady and uniform, and at usual speeds, turbulent."];
const T=["Welcome: four definitions","(i) Ideal fluid","(ii) Steady flow","(iii) Uniform flow","(iv) Turbulent flow","Summary"];''',
 draw=r'''const pan=(i,ox,oy)=>{const on=st===0||st===5||st===i+1;c.save();c.globalAlpha=on?1:.28;c.translate(ox,oy);
 c.strokeStyle=on&&st>0&&st<5?red:line;c.lineWidth=on&&st>0&&st<5?3:1.5;c.strokeRect(0,0,PW,PH);Tx(['(i) Ideal fluid','(ii) Steady flow','(iii) Uniform flow','(iv) Turbulent flow'][i],10,20,ink,13,true);
 if(i===0){const y0=60,y1=150,xm=40;Ln(xm,y0,230,y0,ink,4);Ln(xm,y1,230,y1,ink,4);Tx('ideal',xm,y0-10,good,11,true);
  for(let k=0;k<=4;k++){const y=y0+8+k*(y1-y0-16)/4;Ar(xm,y,xm+50+8*Math.sin(t*2),y,good,2)}
  Tx('real: sticks to the wall',120,y0-10,wl,11,true);const xr=140;for(let k=0;k<=4;k++){const y=y0+8+k*(y1-y0-16)/4,u=(y-y0)/(y1-y0),L=60*4*u*(1-u);Ar(xr,y,xr+4+L,y,wl,2)}
  Tx('no viscosity: flat profile',20,176,good,11,true);Tx('viscous: zero at the wall',20,194,wl,11,true);}
 if(i===1){const gx=24,gy=60,gw=210,gh=100;Ln(gx,gy+gh,gx+gw,gy+gh,mute,1.5);Ln(gx,gy,gx,gy+gh,mute,1.5);Tx('speed at a point',gx+4,gy-8,mute,11);Tx('time \u2192',gx+gw-48,gy+gh+14,mute,11);
  const ph=t*40;c.beginPath();for(let x=0;x<=gw;x+=3)c.lineTo(gx+x,gy+gh*.35);c.strokeStyle=good;c.lineWidth=3;c.stroke();Tx('steady: flat',gx+8,gy+gh*.35-8,good,11,true);
  c.beginPath();for(let x=0;x<=gw;x+=3){const y=gy+gh*.75+14*Math.sin((x+ph)/18);x?c.lineTo(gx+x,y):c.moveTo(gx+x,y)}c.strokeStyle=wl;c.lineWidth=3;c.stroke();Tx('unsteady: changes',gx+8,gy+gh*.75+36,wl,11,true);Tx('\u2202v/\u2202t = 0',gx+110,gy+gh*.35-8,good,11,true)}
 if(i===2){const xa=20,xb=230;Poly([[xa,50],[xb,50],[xb,90],[xa,90]],null,ink,3);for(let k=0;k<4;k++)Ar(xa+20+k*50,70,xa+60+k*50,70,good,2.5);Tx('uniform: same speed everywhere',xa,44,good,11,true);
  Poly([[xa,115],[xb,130],[xb,170],[xa,185]],null,ink,3);
  for(let k=0;k<4;k++){const x=xa+20+k*46,L=10+k*12;Ar(x,150,x+L,150,wl,2.5)}
  Tx('non-uniform: speeds up as it narrows',xa,108,wl,11,true);}
 if(i===3){Tx('laminar',16,60,good,11,true);for(let k=0;k<4;k++){const y=70+k*14;Ln(16,y,236,y,good,2)}
  Tx('turbulent',16,142,red,11,true);for(let k=0;k<5;k++){c.beginPath();for(let x=0;x<=220;x+=4){const y=162+k*10+7*Math.sin(x/9+t*5+k*1.7)+4*Math.sin(x/4+t*7+k);x?c.lineTo(16+x,y):c.moveTo(16,y)}c.strokeStyle=red;c.lineWidth=1.8;c.stroke()}
  Tx('Re < 2000',160,60,good,11,true);Tx('Re > 4000',160,142,red,11,true)}
 c.restore()};
PO.forEach((p,i)=>pan(i,p[0],p[1]));
Cap(['','ideal fluid: no viscosity, flat profile','steady flow: no change with time','uniform flow: no change with place','turbulent flow: irregular mixing, Re > 4000','ideal \u00b7 steady \u00b7 uniform \u00b7 turbulent'][st]);
''')
P['flow-types-definitions'] = r'''
const q=i=>[PO[i][0],PO[i][1]];
return [
[[0,[PO[0][0]+120,PO[0][1]+100],"ideal or real?"],[.3,[PO[1][0]+120,PO[1][1]+100],"steady or unsteady?"],[.55,[PO[2][0]+120,PO[2][1]+100],"uniform or not?"],[.8,[PO[3][0]+120,PO[3][1]+100],"smooth or turbulent?"]],
[[0,[PO[0][0]+60,PO[0][1]+60],"ideal: all layers equally fast"],[.5,[PO[0][0]+170,PO[0][1]+105],"real: fastest in the middle"],[.85,[PO[0][0]+150,PO[0][1]+150],"zero speed at the wall"]],
[[0,[PO[1][0]+100,PO[1][1]+95],"steady: the record is flat"],[.55,[PO[1][0]+100,PO[1][1]+135],"unsteady: it changes with time"]],
[[0,[PO[2][0]+100,PO[2][1]+70],"same speed everywhere"],[.5,[PO[2][0]+60,PO[2][1]+150],"narrow end: slow"],[.85,[PO[2][0]+200,PO[2][1]+150],"narrower: faster"]],
[[0,[PO[3][0]+120,PO[3][1]+90],"smooth layers"],[.5,[PO[3][0]+120,PO[3][1]+175],"irregular zig-zag paths"]],
[[0,[PO[0][0]+120,PO[0][1]+100],"ideal"],[.25,[PO[1][0]+120,PO[1][1]+100],"steady"],[.5,[PO[2][0]+120,PO[2][1]+100],"uniform"],[.75,[PO[3][0]+120,PO[3][1]+100],"turbulent"]]][st]'''
