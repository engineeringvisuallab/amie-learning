from fluid2_common import lesson, P

# ============================================================ Q3(a)  paraboloid
lesson(folder='rotating-fluid-paraboloid', tag='AMIE 2026 Q3(a)', marks=10, topic='Relative equilibrium',
 title='Free surface of a rotating liquid is a paraboloid: voice lesson with BUET-pattern solution',
 meta='Interactive 2D lesson: a liquid in a container rotating about a vertical axis at constant angular velocity; derive that surfaces of equal pressure are paraboloids, z = w^2 r^2 / 2g. Based on AMIE Basic Fluid Mechanics 2026 Q3(a).',
 h1='Spin a glass of water: why the surface bends into a bowl',
 real="a <b>centrifuge</b>, a spinning liquid-mirror telescope, or the whirl of tea stirred in a cup. When a liquid turns with its container, it climbs the wall and dips at the centre. The shape is exactly a parabola, which is how astronomers make a perfect mirror from spinning mercury.",
 hint="The container spins faster and slower. The dots turn with the liquid. The red arrow is the slope of the surface at the moving point.",
 aria='Cross-section of a spinning cylinder of liquid with a parabolic free surface, rotating dots and the slope at a point',
 card='Spinning liquid: the free surface is a paraboloid',
 data=r'''const RC=.2,H0=.3,G=9.81,KX=800,XC=260,YB=420;
const OM=()=>3+5.5*(.5+.5*Math.sin(performance.now()/1000*.5-1.2));
const z0f=w=>H0-w*w*RC*RC/(4*G),zf=(w,r)=>z0f(w)+w*w*r*r/(2*G);
const SOL=[
["<div class='ttl'>Ans. to the Q. No. 3(a)</div>","<u>To show:</u> when a liquid in a container is rotated about a vertical axis with constant angular velocity &omega;, the free surface (a surface of equal pressure) is a paraboloid of revolution.","<u>Condition:</u> relative equilibrium: the liquid turns with the container as one rigid body, so there is no shear and the pressure acts normal to every surface."],
["<u>Solution:</u> Take the axis of rotation as z (upward) and consider a fluid particle of mass dm at radius r. It is in equilibrium under pressure, weight and the inward acceleration a<sub>r</sub> = &omega;&sup2; r (centripetal). Take a small element of area dA and length dr in the radial direction and dz in the vertical direction.","Radial direction (the pressure difference gives the centripetal force):",eq(f("&part;p","&part;r")+" = &rho; &omega;&sup2; r",1),"Vertical direction (no acceleration):",eq(f("&part;p","&part;z")+" = &minus;&rho; g",2)],
["The total change of pressure for small movements dr and dz is",eq("dp = "+f("&part;p","&part;r")+" dr + "+f("&part;p","&part;z")+" dz = &rho; &omega;&sup2; r dr &minus; &rho; g dz",3)],
["On a surface of constant pressure (such as the free surface), dp = 0. From (3),",eq("&rho; &omega;&sup2; r dr = &rho; g dz",4),eq(f("dz","dr")+" = "+f("&omega;&sup2; r","g"),5),"The slope of the surface is proportional to r, so it is steeper far from the axis."],
["Integrating (4) from the vertex (r = 0, z = z<sub>0</sub>) to any point (r, z),",eq("&int; dz = "+f("&omega;&sup2;","g")+" &int; r dr",6),eq("z &minus; z<sub>0</sub> = "+f("&omega;&sup2; r&sup2;","2g"),7)],
["Equation (7) is of the form z &minus; z<sub>0</sub> = K r&sup2;, the equation of a <b>parabola</b>. Rotated about the z-axis it gives a <b>paraboloid of revolution</b>. Every other surface of equal pressure, p = constant in (3), is the same paraboloid, shifted vertically.","<div class='box'><b>Hence proved:</b> the free surface is a paraboloid, z = z<sub>0</sub> + &omega;&sup2; r&sup2;/2g.</div>",TH+" the height of the liquid at the wall above the vertex is h = &omega;&sup2; R&sup2;/2g."]];
const N=[
"Welcome. Spin a glass of water, and the surface forms a bowl: low in the centre and high at the wall. We must show that this surface is exactly a paraboloid. Watch the animation: the container speeds up and slows down, and the dots move with the liquid. The liquid turns with the container as one body, which is called relative equilibrium.",
"Step one. Look at one small piece of liquid at radius r. As it moves in a circle, it must be pulled towards the axis with the acceleration omega squared r. What pulls it in? The pressure on the outer side is higher than the pressure on the inner side. So, in the sideways direction, the pressure grows with r: the change of p with r equals rho omega squared r. In the up and down direction, nothing accelerates, so the change of p with z is minus rho g, just as in still water.",
"Step two. Combine both directions. If we move a small distance dr outward and dz upward, the change in pressure is the sum of the two effects: rho omega squared r d r, minus rho g d z. This one equation describes the pressure everywhere in the spinning liquid.",
"Step three. The free surface touches the air, where the pressure is the same everywhere. So along the surface, dp is zero. Put dp equal to zero, and rho cancels. We get omega squared r d r equals g d z, which means d z over d r equals omega squared r over g. This is the slope of the surface. The red arrow shows it: the slope is zero at the centre and gets steeper as r grows.",
"Step four. Integrate. Start at the lowest point, the vertex, at r equal to zero. The integral of d z is z minus z zero. The integral of r d r is r squared over two. So z minus z zero equals omega squared r squared over two g.",
"Step five. This has the form z equals a constant times r squared: it is the equation of a parabola. Turning a parabola about its vertical axis gives a paraboloid of revolution. This proves the statement. The same works for every surface of constant pressure, only the height changes. At the wall, the liquid stands higher than the vertex by omega squared R squared over two g."];
const T=["Welcome: spinning water","Part 1: forces on a particle","Part 2: the pressure change dp","Part 3: constant pressure: dp = 0","Part 4: integrate","Part 5: a paraboloid"];''',
 draw=r'''const w=OM(),RP=RC*KX;
Poly([[XC-RP,YB-340],[XC-RP,YB],[XC+RP,YB],[XC+RP,YB-340]],null,ink,4);
c.beginPath();c.moveTo(XC-RP,YB);for(let i=-40;i<=40;i++){const r=RC*i/40;c.lineTo(XC+r*KX,YB-zf(w,Math.abs(r))*KX)}c.lineTo(XC+RP,YB);c.closePath();c.fillStyle=wc;c.fill();
c.beginPath();for(let i=-40;i<=40;i++){const r=RC*i/40;const X=XC+r*KX,Y=YB-zf(w,Math.abs(r))*KX;i>-40?c.lineTo(X,Y):c.moveTo(X,Y)}c.strokeStyle=wl;c.lineWidth=3.5;c.stroke();
Ln(XC,YB-250,XC,YB+8,mute,1.2,true);Tx('axis',XC+4,YB-252,mute,11);
for(let i=0;i<14;i++){const r=RC*((i*37)%100)/100*.95,a=t*w*.25+i*2.1,x=XC+r*KX*Math.cos(a),yy=YB-(.04+((i*53)%60)/100*zf(w,r))*KX*.9;c.fillStyle=ink;c.beginPath();c.arc(x,Math.max(YB-zf(w,r)*KX+10,yy),2.5,0,7);c.fill()}
Tx('\u03c9 = '+w.toFixed(1)+' rad/s',24,40,ink,14,true);Ar(XC+RP+24,YB-60,XC+RP+24,YB-110,mute,2);Tx('spin',XC+RP+10,YB-46,mute,11);
const rp=RC*(.55+.35*Math.sin(t*.7)),X1=XC+rp*KX,Y1=YB-zf(w,rp)*KX,sl=w*w*rp/G;
if(st>=1){Ar(X1+0,Y1+46,X1,Y1+8,red,3);Tx('p',X1-6,Y1+62,red,12,true);Ar(X1-40,Y1+30,X1-6,Y1+30,good,2.5);Tx('\u03c9\u00b2r',X1-70,Y1+34,good,11,true);Ar(X1,Y1-4,X1,Y1-4+0.01,ink,1);}
if(st>=3){const L=70,d=Math.hypot(1,sl);Ar(X1-L/d,Y1+L*sl/d,X1+L/d,Y1-L*sl/d,red,3);Dt(X1,Y1,red);Tx('dz/dr = \u03c9\u00b2r/g = '+sl.toFixed(2),X1-60,Y1-18,red,12,true)}
if(st>=4){Dm(XC+RP+50,YB-z0f(w)*KX,YB-zf(w,RC)*KX,good);Tx('h = \u03c9\u00b2R\u00b2/2g = '+(w*w*RC*RC/(2*G)*100).toFixed(1)+' cm',XC+RP-120,YB-zf(w,RC)*KX-14,good,12,true);Dt(XC,YB-z0f(w)*KX,good);Tx('vertex z0',XC+8,YB-z0f(w)*KX+16,good,11,true)}
Cap(['','dp/dr = \u03c1\u03c9\u00b2r,  dp/dz = \u2212\u03c1g','dp = \u03c1\u03c9\u00b2r dr \u2212 \u03c1g dz','free surface: dp = 0 \u2192 dz/dr = \u03c9\u00b2r/g','z \u2212 z0 = \u03c9\u00b2r\u00b2/2g','z = K r\u00b2: a paraboloid'][st]);
if(st>=5)Tx('z \u2212 z0 = \u03c9\u00b2 r\u00b2 / 2g',24,70,red,16,true);
''')
P['rotating-fluid-paraboloid'] = r'''
const w=OM(),RP=RC*KX,rp=RC*(.55+.35*Math.sin(performance.now()/1000*.7)),X1=XC+rp*KX,Y1=YB-zf(w,rp)*KX;
return [
[[0,[XC,YB-120],"liquid turns with the container"],[.4,[XC,YB-z0f(w)*KX],"low in the middle"],[.75,[XC+RP,YB-zf(w,RC)*KX],"high at the wall"]],
[[0,[X1,Y1+30],"a particle at radius r"],[.45,[X1-30,Y1+30],"pulled inward: \u03c9\u00b2r"],[.8,[X1,Y1+50],"pressure grows with r"]],
[[0,[X1,Y1+30],"sideways change of p"],[.5,[X1,Y1+50],"upward change of p"]],
[[0,[X1,Y1],"on the surface the pressure is constant"],[.6,[X1+30,Y1-30],"the slope depends on r"]],
[[0,[XC,YB-z0f(w)*KX],"start at the vertex"],[.6,[XC+RP,YB-zf(w,RC)*KX],"integrate out to the wall"]],
[[0,[XC,YB-z0f(w)*KX],"z = K r\u00b2"],[.6,[XC+RP/2,YB-zf(w,RC/2)*KX],"a parabola, spun: a paraboloid"]]][st]'''

# ============================================================ Q3(b)  closed vessel
lesson(folder='rotating-closed-vessel', tag='AMIE 2026 Q3(b)', marks=10, topic='Relative equilibrium',
 title='Closed cylinder rotated until the base centre pressure is zero: voice lesson with BUET-pattern solution',
 meta='Interactive 2D lesson: a closed cylinder (210 mm diameter, 1.1 m high) holds water to 0.7 m. Find the speed at which the pressure at the centre of the base just falls to zero, using conservation of air volume and the paraboloid. Based on AMIE Basic Fluid Mechanics 2026 Q3(b).',
 h1='Spin a closed tank until the bottom centre is dry',
 real="a <b>closed tank on a rotating machine</b>, a centrifugal separator or a rotating storage drum. As it spins, the water is thrown outward and the air gathers on the axis. At a certain speed the air touches the base, and the pressure at the centre of the base is no longer felt.",
 hint="The speed increases from zero. The air (white) makes a paraboloid hole that opens to the lid, and finally its tip reaches the base at the centre.",
 aria='A tall closed cylinder with water forming a paraboloid hollow as it spins, until the vertex touches the base',
 card='Closed spinning cylinder: air touches the base centre',
 data=r'''const RR=.105,HC=1.1,HW0=.7,G=9.81;
const R0S=2*RR*RR*(HC-HW0)/HC,R0=Math.sqrt(R0S),WF=Math.sqrt(2*G*HC/R0S),NF=WF*60/(2*Math.PI),ZR=WF*WF*RR*RR/(2*G);
const n=(x,d)=>x.toFixed(d);
const XC=250,YB=430,KX=1000,KY=270,RP=RR*KX;
const z0w=w=>{let a=-3,b=HC;for(let i=0;i<60;i++){const m=(a+b)/2;let v=0;for(let k=0;k<120;k++){const r=RR*(k+.5)/120,z=Math.min(HC,Math.max(0,m+w*w*r*r/(2*G)));v+=z*2*Math.PI*r*RR/120}if(v>Math.PI*RR*RR*HW0)b=m;else a=m}return (a+b)/2};
const zs=(w,z0,r)=>Math.min(HC,Math.max(0,z0+w*w*r*r/(2*G)));
const SOL=[
["<div class='ttl'>Ans. to the Q. No. 3(b)</div>","<u>Given:</u> closed cylinder, diameter D = 210 mm (R = "+RR+" m), height H = "+HC+" m, water depth at rest h = "+HW0+" m.","<u>Assumed:</u> g = 9.81 m/s&sup2;; the air above the water stays at the same volume (the vessel is closed and the air is not compressed).","<u>To find:</u> the speed of rotation N for which the pressure at the centre of the base is just zero."],
["<u>Solution:</u> Volume of air at rest,",eq("V<sub>air</sub> = &pi; R&sup2; (H &minus; h) = &pi; (0.105)&sup2; &times; "+(HC-HW0).toFixed(1)+" = "+n(Math.PI*RR*RR*(HC-HW0),5)+" m&sup3;",1),"When the pressure at the centre of the base is just zero, the vertex of the paraboloid touches the base centre, so the surface is z = &omega;&sup2; r&sup2;/2g (with z measured from the base)."],
["Test: the height of the paraboloid at the wall would be z<sub>R</sub> = H R&sup2;/r<sub>0</sub>&sup2; &gt; H, so the surface reaches the lid at a radius r<sub>0</sub> &lt; R, where z = H:",eq("H = "+f("&omega;&sup2; r<sub>0</sub>&sup2;","2g")+" &nbsp;"+IM+"&nbsp; r<sub>0</sub>&sup2; = "+f("2gH","&omega;&sup2;"),2),"The air now fills the bowl of the paraboloid between the surface and the lid, a paraboloid of volume (half of the cylinder of radius r<sub>0</sub> and height H):",eq("V<sub>air</sub> = &frac12; &pi; r<sub>0</sub>&sup2; H",3)],
["Air volume is unchanged, so from (1) and (3),",eq("&pi; R&sup2; (H &minus; h) = &frac12; &pi; r<sub>0</sub>&sup2; H",4),eq("r<sub>0</sub>&sup2; = "+f("2 R&sup2; (H &minus; h)","H")+" = "+f("2 &times; "+n(RR*RR,6)+" &times; 0.4","1.1")+" = "+n(R0S,6)+" m&sup2;",5),eq("r<sub>0</sub> = "+n(R0,4)+" m  (&lt; R = 0.105 m, so the assumption is correct)",6)],
["Angular velocity from (2),",eq("&omega;&sup2; = "+f("2gH","r<sub>0</sub>&sup2;")+" = "+f("2 &times; 9.81 &times; 1.1",n(R0S,6))+" = "+n(WF*WF,1),7),eq("&omega; = "+n(WF,2)+" rad/s",8)],
["Speed in revolutions per minute,",eq("N = "+f("60 &omega;","2&pi;")+" = "+f("60 &times; "+n(WF,2),"2&pi;")+" = "+n(NF,1)+" rpm",9),"<div class='box'><b>Ans.</b> &nbsp; N &asymp; "+n(NF,0)+" rpm</div>"],
["<u>Check:</u> z<sub>R</sub> = &omega;&sup2; R&sup2;/2g = "+n(ZR,3)+" m &gt; H = 1.1 m, so the surface does reach the lid before the wall &nbsp;&#10003;. "+TH+" the pressure at the centre of the base becomes zero at about "+n(NF,0)+" rpm."]];
const N=[
"Welcome. A closed tall cylinder, two hundred ten millimetres across and one point one metres high, is filled with water to zero point seven metres. We spin it about its vertical axis. As it speeds up, the water is thrown outward and a hollow forms around the axis. We want the speed at which the hollow reaches the base, so that the pressure at the centre of the base is just zero.",
"Step one. The vessel is closed, so the air cannot escape, and its volume does not change. At rest, the air fills a cylinder of height one point one minus zero point seven, which is zero point four metres. So the air volume is pi R squared times zero point four. When the tip of the hollow touches the base centre, the surface is just the paraboloid z equals omega squared r squared over two g.",
"Step two. How high would that paraboloid be at the wall? We find it is more than one point one metres, higher than the vessel. So the hollow reaches the lid before it reaches the wall. Look at the animation: the surface hits the lid at a radius r zero, smaller than R. The air is then the bowl inside the paraboloid, up to the lid. The volume of a paraboloid bowl is exactly one half of the cylinder around it: one half pi r zero squared times H.",
"Step three. Set the two air volumes equal. Pi R squared times zero point four equals one half pi r zero squared times one point one. This gives r zero squared equals two R squared times zero point four, over one point one, which is "+n(R0S,5)+" square metres. So r zero is "+n(R0,3)+" metres, less than R, as assumed.",
"Step four. At the lid, the height is H, at radius r zero. Put them in the paraboloid equation: H equals omega squared r zero squared over two g. So omega squared is two g H over r zero squared, which is "+n(WF*WF,0)+", and omega is "+n(WF,1)+" radians per second.",
"Step five. To get revolutions per minute, multiply omega by sixty and divide by two pi. The result is "+n(NF,0)+" revolutions per minute.",
"Step six. Check. At this speed, the paraboloid would stand "+n(ZR,2)+" metres high at the wall, more than the one point one metre of the vessel, so the surface really hits the lid first. The pressure at the centre of the base falls to zero at about "+n(NF,0)+" revolutions per minute."];
const T=["Welcome: a spinning closed cylinder","Part 1: the air volume is fixed","Part 2: the hollow reaches the lid","Part 3: find r0","Part 4: find omega","Part 5: revolutions per minute","Part 6: check and conclude"];''',
 draw=r'''const ph=(t*.18)%1.3,s=Math.min(1,ph),w=(st>=4?1:s)*WF,z0=z0w(w);
Poly([[XC-RP,YB-HC*KY],[XC-RP,YB],[XC+RP,YB],[XC+RP,YB-HC*KY]],null,ink,5);
c.beginPath();for(let i=-40;i<=40;i++){const r=RR*i/40,X=XC+r*KX,Y=YB-zs(w,z0,Math.abs(r))*KY;i>-40?c.lineTo(X,Y):c.moveTo(X,Y)}c.lineTo(XC+RP,YB-HC*KY);c.lineTo(XC-RP,YB-HC*KY);c.closePath();c.globalAlpha=.9;c.fillStyle=cd;c.fill();c.globalAlpha=1;
c.beginPath();c.moveTo(XC-RP,YB);for(let i=-40;i<=40;i++){const r=RR*i/40;c.lineTo(XC+r*KX,YB-zs(w,z0,Math.abs(r))*KY)}c.lineTo(XC+RP,YB);c.closePath();c.fillStyle=wc;c.fill();
c.beginPath();for(let i=-40;i<=40;i++){const r=RR*i/40,X=XC+r*KX,Y=YB-zs(w,z0,Math.abs(r))*KY;i>-40?c.lineTo(X,Y):c.moveTo(X,Y)}c.strokeStyle=wl;c.lineWidth=3;c.stroke();
Poly([[XC-RP,YB-HC*KY],[XC-RP,YB],[XC+RP,YB],[XC+RP,YB-HC*KY]],null,ink,5);Ln(XC-RP-4,YB-HC*KY,XC+RP+4,YB-HC*KY,ink,6);
Tx('closed lid',XC+RP+10,YB-HC*KY+4,mute,11);Tx('air',XC-8,YB-HC*KY+24,mute,12,true);
Tx('N = '+(w*60/2/Math.PI).toFixed(0)+' rpm',24,40,ink,14,true);Tx('(width stretched ~4\u00d7 for clarity)',24,58,mute,11);
Dm(XC+RP+40,YB-HC*KY,YB,mute);Tx('1.1 m',XC+RP+46,YB-HC*KY/2,mute,12,true);
if(st>=1){Dm(XC-RP-30,YB-HW0*KY,YB,wl);Tx('0.7 m at rest',24,YB-HW0*KY/2,wl,12,true);Ln(XC-RP-36,YB-HW0*KY,XC-RP,YB-HW0*KY,wl,1.5,true)}
if(st>=2){const X1=XC+R0*KX;Dt(X1,YB-HC*KY,red);Dt(XC-R0*KX,YB-HC*KY,red);Dh(YB-HC*KY-14,XC,X1,red);Tx('r0',XC+R0*KX/2-6,YB-HC*KY-20,red,13,true)}
if(st>=4){Dt(XC,YB-z0*KY,good);Tx('vertex touches the base: p = 0',XC-84,YB+22,good,12,true)}
Cap(['','air volume stays the same','the surface meets the lid at r0 < R','\u00bd \u03c0 r0\u00b2 H = \u03c0 R\u00b2 (H \u2212 h)','H = \u03c9\u00b2 r0\u00b2 / 2g','N = 60 \u03c9 / 2\u03c0','check: z_R > H, so the lid comes first'][st]);
if(st>=3)Tx('r0\u00b2 = '+n(R0S,5)+' m\u00b2,  r0 = '+n(R0,4)+' m',24,490,red,13,true);
if(st>=4)Tx('\u03c9 = '+n(WF,2)+' rad/s',24,470,good,13,true);
if(st>=5)Tx('N = '+n(NF,1)+' rpm',24,450,good,14,true);
''')
P['rotating-closed-vessel'] = r'''
return [
[[0,[XC,YB-80],"water at 0.7 m, closed vessel"],[.5,[XC,YB-HC*KY+30],"air above the water"],[.85,[XC+RP,YB-HC*KY],"the lid"]],
[[0,[XC,YB-HC*KY+30],"air volume = \u03c0R\u00b2 \u00d7 0.4"],[.6,[XC,YB],"vertex touches the base"]],
[[0,[XC+R0*KX,YB-HC*KY],"the surface meets the lid here"],[.6,[XC+RP,YB-HC*KY],"r0 is less than R"]],
[[0,[XC+R0*KX/2,YB-HC*KY-14],"r0"],[.6,[200,490],"r0\u00b2 = 0.00802 m\u00b2"]],
[[0,[XC+R0*KX,YB-HC*KY],"z = H at r = r0"],[.6,[110,470],"\u03c9 = 51.9 rad/s"]],
[[0,[110,450],"N = 60\u03c9/2\u03c0 = 495 rpm"]],
[[0,[XC+RP,YB-HC*KY],"the lid is reached first"],[.6,[XC,YB],"p = 0 at the centre of the base"]]][st]'''

# ============================================================ Q4(b)  moving vane
lesson(folder='jet-moving-vane', tag='AMIE 2026 Q4(b)', marks=12, topic='Jets & impulse',
 title='Jet striking a moving curved vane: voice lesson with BUET-pattern solution',
 meta='Interactive 2D lesson: a 25 mm jet at 24 m/s and 45 degrees strikes a curved vane moving at 12 m/s. Draw the velocity triangles, find the inlet angle, the force on the vane and the efficiency (outlet angle 15 degrees, 5 per cent loss of relative velocity). Based on AMIE Basic Fluid Mechanics 2026 Q4(b).',
 h1='A jet pushes a moving vane: how much of its energy is used?',
 real="a <b>Pelton wheel</b> or a water-wheel turbine. A jet hits the curved buckets, which move away. Water speed measured by the bucket (the <i>relative</i> velocity) is smaller than the jet speed, and the vane turns the water around so that it gives up almost all of its sideways momentum.",
 hint="Two velocity triangles are drawn to scale: at inlet (left) and outlet (right). Black is the vane speed, blue the jet, green the relative velocity.",
 aria='A curved vane moving to the right with a jet hitting it at 45 degrees, with inlet and outlet velocity triangles drawn to scale',
 card='Jet on a moving vane: velocity triangles, force and efficiency',
 data=r'''const V1=24,AL=45,U=12,DJ=.025,LOSS=.05,PHI=15,RHO=1000;
const A=Math.PI/4*DJ*DJ,MD=RHO*A*V1,AR=AL*Math.PI/180,VW1=V1*Math.cos(AR),VF1=V1*Math.sin(AR);
const VR1=Math.hypot(VW1-U,VF1),THV=Math.atan2(VF1,VW1-U)*180/Math.PI,VR2=(1-LOSS)*VR1,PR=PHI*Math.PI/180;
const VW2=VR2*Math.cos(PR)-U,VF2=VR2*Math.sin(PR),FX=MD*(VW1+VW2),PW=FX*U,KE=.5*MD*V1*V1,ETA=PW/KE;
const n=(x,d)=>x.toFixed(d);
const S=6,O1=[50,420],O2=[300,420];
const SOL=[
["<div class='ttl'>Ans. to the Q. No. 4(b)</div>","<u>Given:</u> jet diameter d = 25 mm; jet speed v<sub>1</sub> = "+V1+" m/s at &alpha; = "+AL+"&deg; to the horizontal; vane speed u = "+U+" m/s (horizontal); vane angle at outlet &phi; = "+PHI+"&deg;; loss of relative velocity = 5%.","<u>Assumed:</u> water is used by a series of vanes, so the whole jet discharge works (mass rate = &rho; a v<sub>1</sub>); the outlet relative velocity leaves backwards at &phi; to the direction of motion; &rho; = 1000 kg/m&sup3;.","<u>To find:</u> (i) inlet angle &theta; of the vane; (ii) force on the vane in the direction of motion; (iii) efficiency."],
["<u>Inlet velocity triangle.</u> Components of the jet velocity,",eq("v<sub>w1</sub> = v<sub>1</sub> cos 45&deg; = "+n(VW1,2)+" m/s,   v<sub>f1</sub> = v<sub>1</sub> sin 45&deg; = "+n(VF1,2)+" m/s",1),"Relative velocity of the jet with respect to the vane,",eq("v<sub>r1</sub> = &radic;[(v<sub>w1</sub> &minus; u)&sup2; + v<sub>f1</sub>&sup2;] = &radic;["+n(VW1-U,2)+"&sup2; + "+n(VF1,2)+"&sup2;] = "+n(VR1,2)+" m/s",2)],
["<u>(i) Inlet angle of the vane</u> (the vane must be tangent to v<sub>r1</sub> so that the jet enters without shock):",eq("tan&theta; = "+f("v<sub>f1</sub>","v<sub>w1</sub> &minus; u")+" = "+f(n(VF1,2),n(VW1-U,2))+" = "+n(VF1/(VW1-U),3),3),eq("&theta; = "+n(THV,1)+"&deg;",4),"<div class='box'><b>Ans. (i)</b> &nbsp; &theta; &asymp; "+n(THV,1)+"&deg;</div>"],
["<u>Outlet velocity triangle.</u> With 5% loss of relative velocity,",eq("v<sub>r2</sub> = 0.95 v<sub>r1</sub> = 0.95 &times; "+n(VR1,2)+" = "+n(VR2,2)+" m/s",5),"Absolute velocity along the motion at outlet (the relative velocity leaves backwards at 15&deg;),",eq("v<sub>w2</sub> = v<sub>r2</sub> cos 15&deg; &minus; u = "+n(VR2*Math.cos(PR),2)+" &minus; "+U+" = "+n(VW2,2)+" m/s (backwards)",6)],
["<u>(ii) Force on the vane</u> in the direction of motion, from the momentum equation. Mass rate,",eq("&#7745; = &rho; a v<sub>1</sub> = 1000 &times; "+n(A*1e4,3)+" &times; 10<sup>&minus;4</sup> &times; 24 = "+n(MD,2)+" kg/s",7),eq("F<sub>x</sub> = &#7745; (v<sub>w1</sub> + v<sub>w2</sub>) = "+n(MD,2)+" &times; ("+n(VW1,2)+" + "+n(VW2,2)+") = "+n(FX,1)+" N",8),"<div class='box'><b>Ans. (ii)</b> &nbsp; F<sub>x</sub> &asymp; "+n(FX,0)+" N</div>"],
["<u>(iii) Efficiency</u> = work done on the vane per second / kinetic energy of the jet per second:",eq("Work = F<sub>x</sub> u = "+n(FX,1)+" &times; 12 = "+n(PW,0)+" W",9),eq("KE = &frac12; &#7745; v<sub>1</sub>&sup2; = &frac12; &times; "+n(MD,2)+" &times; 24&sup2; = "+n(KE,0)+" W",10),eq("&eta; = "+f(n(PW,0),n(KE,0))+" = "+n(ETA,3)+"",11),"<div class='box'><b>Ans. (iii)</b> &nbsp; &eta; &asymp; "+n(ETA*100,1)+"%</div>"],
["<u>Check:</u> &eta; = 2u(v<sub>w1</sub> + v<sub>w2</sub>)/v<sub>1</sub>&sup2; = 2 &times; 12 &times; "+n(VW1+VW2,2)+"/576 = "+n(ETA,3)+" &nbsp;&#10003;. "+TH+" the vane must have an inlet angle of about "+n(THV,0)+"&deg;, takes a force of about "+n(FX,0)+" N and uses about "+n(ETA*100,0)+"% of the jet energy."]];
const N=[
"Welcome. A jet of water, twenty-five millimetres wide, travels at twenty-four metres per second at forty-five degrees. It hits a curved vane that moves away at twelve metres per second. We must find the angle at which the vane should receive the water, the force on the vane, and the efficiency. The key tool is the velocity triangle: it keeps track of the water speed as seen from the ground and as seen from the moving vane.",
"Step one. Break the jet velocity into two parts. The horizontal part, in the direction of the vane's motion, is twenty-four cosine forty-five, which is "+n(VW1,2)+" metres per second. The vertical part is the same, "+n(VF1,2)+". The vane is running away at twelve, so the water approaches it at only "+n(VW1,2)+" minus twelve, which is "+n(VW1-U,2)+" horizontally. Together with the vertical part, the relative speed is "+n(VR1,2)+" metres per second. This is the green side of the inlet triangle.",
"Step two. Part one of the question: the inlet angle of the vane. For the water to glide onto the vane without shock, the vane must point along the relative velocity. The tangent of the angle is the vertical part, "+n(VF1,2)+", over the horizontal relative part, "+n(VW1-U,2)+". This gives an angle of "+n(THV,1)+" degrees.",
"Step three. Now the outlet. The water slides over the curved vane, losing five percent of its relative speed to friction, so the relative speed becomes zero point nine five times "+n(VR1,2)+", which is "+n(VR2,2)+" metres per second. The vane turns it backwards at fifteen degrees. Its horizontal part, backwards, is "+n(VR2,2)+" cosine fifteen, which is "+n(VR2*Math.cos(PR),2)+", and the vane itself moves forward at twelve, so, seen from the ground, the water goes backwards at "+n(VW2,2)+" metres per second.",
"Step four. The force on the vane comes from the change in the water's horizontal momentum. The mass of water per second is one thousand, times the jet area, times twenty-four, which is "+n(MD,2)+" kilograms per second. The water arrives with "+n(VW1,2)+" forward and leaves with "+n(VW2,2)+" backwards, a total change of "+n(VW1+VW2,2)+" metres per second. So the force is "+n(MD,2)+" times "+n(VW1+VW2,2)+", which is "+n(FX,0)+" newtons.",
"Step five. Efficiency is the useful power divided by the power in the jet. The force, "+n(FX,0)+" newtons, moves at twelve metres per second, so the work is "+n(PW,0)+" watts. The kinetic energy of the jet in one second is half the mass rate times twenty-four squared, which is "+n(KE,0)+" watts. The ratio is "+n(ETA,3)+", or "+n(ETA*100,1)+" percent.",
"Step six. Check with the short formula: two u times the sum of the two horizontal speeds, over v one squared, gives the same "+n(ETA,3)+". So the vane inlet angle is about "+n(THV,0)+" degrees, the force is about "+n(FX,0)+" newtons, and the efficiency is about "+n(ETA*100,0)+" percent."];
const T=["Welcome: a jet and a moving vane","Part 1: the inlet triangle","Part 2: the inlet angle of the vane","Part 3: the outlet triangle","Part 4: force from momentum","Part 5: efficiency","Part 6: check and conclude"];''',
 draw=r'''const vx=250+30*Math.sin(t*1.2);
c.strokeStyle=ink;c.lineWidth=7;c.beginPath();c.moveTo(vx-30,150);c.quadraticCurveTo(vx+70,140,vx+30,60);c.stroke();Tx('vane',vx+38,110,ink,12,true);Ar(vx-20,180,vx+30,180,ink,3);Tx('u = 12 m/s',vx-30,200,ink,12,true);
Ar(70,210,vx-28,150,wl,4);Tx('jet 24 m/s',60,232,wl,12,true);Tx('45\u00b0',90,204,mute,12,true);
Tx('d = 25 mm',70,248,mute,11);
const tri=(O,pts)=>{pts.forEach(p=>Ar(O[0]+p[0]*S,O[1]-p[1]*S,O[0]+p[2]*S,O[1]-p[3]*S,p[4],p[5]||3))};
if(st>=1){tri(O1,[[0,0,U,0,ink],[0,0,VW1,VF1,wl],[U,0,VW1,VF1,good]]);Tx('u = 12',O1[0]+U*S/2-16,O1[1]+18,ink,12,true);Tx('v1 = 24',O1[0]+20,O1[1]-VF1*S/2-14,wl,12,true);Tx('v_r1 = '+n(VR1,2),O1[0]+U*S+20,O1[1]-VF1*S/2+30,good,12,true);Dm(O1[0]-12,O1[1],O1[1]-VF1*S,mute);Tx('v_f1 = '+n(VF1,2),O1[0]-48,O1[1]+34,mute,11);Tx('v_w1 = '+n(VW1,2),O1[0]+VW1*S-30,O1[1]+34,mute,11);Tx('inlet',O1[0],O1[1]+54,ink,12,true)}
if(st>=2){c.beginPath();c.arc(O1[0]+U*S,O1[1],26,-Math.PI,-Math.PI+THV*Math.PI/180*0+0);c.strokeStyle=red;c.lineWidth=2.5;c.beginPath();c.arc(O1[0]+U*S,O1[1],28,-THV*Math.PI/180,0);c.stroke();Tx('\u03b8 = '+n(THV,1)+'\u00b0',O1[0]+U*S+30,O1[1]-6,red,13,true)}
if(st>=3){tri(O2,[[0,0,U,0,ink],[U,0,U-VR2*Math.cos(PR),VR2*Math.sin(PR),good],[0,0,U-VR2*Math.cos(PR),VR2*Math.sin(PR),wl]]);Tx('v_r2 = '+n(VR2,2),O2[0]-40,O2[1]-VR2*Math.sin(PR)*S-40,good,12,true);Tx('v2 (backwards) '+n(VW2,2),O2[0]-80,O2[1]+34,wl,12,true);Tx('15\u00b0',O2[0]+U*S-60,O2[1]-14,red,12,true);Tx('outlet',O2[0],O2[1]+54,ink,12,true)}
if(st>=4)Tx('F_x = '+n(MD,2)+' \u00d7 ('+n(VW1,2)+' + '+n(VW2,2)+') = '+n(FX,0)+' N',190,300,red,14,true);
if(st>=5)Tx('\u03b7 = '+n(PW,0)+' / '+n(KE,0)+' = '+n(ETA*100,1)+'%',190,324,good,14,true);
Cap(['','inlet triangle: u, v1, v_r1','tan\u03b8 = v_f1 / (v_w1 \u2212 u)','outlet triangle: v_r2 = 0.95 v_r1','force = mass rate \u00d7 change of velocity','efficiency = work / jet energy','check: \u03b7 = 2u(v_w1+v_w2)/v1\u00b2'][st]);
''')
P['jet-moving-vane'] = r'''
return [
[[0,[70,210],"the jet, 24 m/s at 45\u00b0"],[.45,[270,100],"the curved vane"],[.8,[270,180],"moving away at 12 m/s"]],
[[0,[O1[0]+VW1*S/2,O1[1]-VF1*S/2],"v1 = 24 m/s"],[.35,[O1[0]+U*S/2,O1[1]],"u = 12 m/s"],[.7,[O1[0]+(U+VW1)*S/2,O1[1]-VF1*S/2],"v_r1: speed seen from the vane"]],
[[0,[O1[0]+U*S,O1[1]],"angle between u and v_r1"],[.6,[O1[0]+U*S+40,O1[1]-6],"\u03b8 = "+n(THV,1)+"\u00b0"]],
[[0,[O2[0]+U*S,O2[1]],"relative velocity leaves backwards"],[.5,[O2[0]+(U-VR2*Math.cos(PR)/2)*S,O2[1]-VR2*Math.sin(PR)*S/2],"v_r2 = 0.95 v_r1"],[.85,[O2[0]-20,O2[1]-VR2*Math.sin(PR)*S],"absolute speed at outlet"]],
[[0,[O1[0]+VW1*S/2,O1[1]-VF1*S/2],"momentum in"],[.5,[O2[0]-20,O2[1]-VR2*Math.sin(PR)*S],"momentum out"],[.85,[190,300],"F_x = "+n(FX,0)+" N"]],
[[0,[190,300],"force \u00d7 speed = work"],[.6,[190,324],"\u03b7 = "+n(ETA*100,1)+"%"]],
[[0,[190,324],"\u03b8 = "+n(THV,0)+"\u00b0, F = "+n(FX,0)+" N, \u03b7 = "+n(ETA*100,0)+"%"]]][st]'''
