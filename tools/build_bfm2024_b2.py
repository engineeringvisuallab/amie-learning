# BFM Oct 2024, batch 2. Reuses the helpers of batch 1. Run from repo root.
import re
b1=open('tools/build_bfm2024_b1.py',encoding='utf-8').read()
exec(b1[:b1.index("add('bf24-flow-definitions'")])
raw_q=open('assets/questions_bfm.js',encoding='utf-8').read()
Q=json.JSONDecoder().raw_decode(raw_q[raw_q.index('AMIEQ.bfm=')+10:])[0]['2024']
QDATA={k:[Q[k][0],re.search(r'</b>(.*?)</div><span class="exm">',Q[k][1],re.S).group(1)] for k in ('Q2(a)','Q3(a)','Q5(a)','Q6(a)','Q6(b)','Q7(a)')}

add('bf24-euler-bernoulli','Q2(a)','Q1(a)','Euler equation and Bernoulli equation',
 'Pressure and weight together accelerate the small element.','Pipe flow, nozzles and flow meters all start from this equation.',
 [('Element','Take a small fluid element along a streamline.',[("<u>Basic concept:</u> take an element of length ds and area dA on a streamline. Flow is ideal (no viscosity).","The only forces along s are pressure and weight."),("Mass = ρ dA ds, weight = ρg dA ds, angle with vertical = θ, cos θ = ${f('dz','ds')}","")]),
  ('Forces','Apply the second law of Newton along the streamline.',[("p dA − (p + ${f('∂p','∂s')} ds) dA − ρg dA ds cos θ = ρ dA ds a<sub>s</sub>","Force = mass × acceleration."),("a<sub>s</sub> = V ${f('∂V','∂s')} + ${f('∂V','∂t')} = V ${f('dV','ds')}","Steady flow: ∂V/∂t = 0.")]),
  ('Euler','Divide by the mass and we get the Euler equation.',[("<div class='box'>${f('dp','ρ')} + g dz + V dV = 0 &nbsp; (Euler equation)</div>","")]),
  ('Bernoulli','Integrate for constant density.',[("∫ ${f('dp','ρ')} + ∫ g dz + ∫ V dV = constant","ρ is constant (incompressible)."),("<div class='box'>${f('p','γ')} + ${f('V²','2g')} + z = constant &nbsp; (Bernoulli equation)</div>","Divide by g; γ = ρg.")]),
  ('Terms','Explain each term.',[("p/γ = pressure head: energy per unit weight due to pressure (m).",""),("V²/2g = velocity head: kinetic energy per unit weight (m).",""),("z = elevation head: potential energy per unit weight above a datum (m).",""),("The sum is the total head. Valid for steady, incompressible, frictionless flow along one streamline with no pump or turbine.","")])],
 "win(-4,4,-4,4);frame();const F=x=>0.3*x;plot(F,mute,2,false,-4,4);const x=(k*2)%5-2.5;ln2(x-0.6,F(x-0.6),x+0.6,F(x+0.6),wire,16);ln2(x-1.8,F(x-1.8),x-0.6,F(x-0.6),good,3);ln2(x+1.8,F(x+1.8),x+0.6,F(x+0.6),red,3);ln2(x,F(x),x,F(x)-1.8,red,3);tx('p (green), p + dp and weight (red)',14,28,ink,14);")
add('bf24-metacentre','Q3(a)','Q4(a)','Metacentre and stability of a floating body',
 'Watch where M lies compared with G while the body tilts.','A ship returns upright only if its metacentre is above its centre of gravity.',
 [('Define','Define metacentre and metacentric height.',[("<u>Metacentre (M):</u> the point where the line of action of the buoyant force, after a small tilt, cuts the original vertical axis of the body.","G = centre of gravity, B = centre of buoyancy."),("<u>Metacentric height (GM):</u> the distance between G and M.","")]),
  ('Shift','When the body tilts, the centre of buoyancy shifts.',[("Tilt the body by a small angle θ. A wedge leaves the water on one side and an equal wedge enters on the other, so B moves to B′.","The displaced volume V stays the same."),("Moment of the wedges = γθ ∫x² dA = γθI","I = second moment of the water-line area about the tilt axis.")]),
  ('BM','Equate the two moments.',[("F<sub>B</sub> × BB′ = γV × BM × θ = γθI","BB′ = BM θ, F_B = γV."),("BM = ${f('I','V')}, &nbsp; GM = BM − BG = ${f('I','V')} − BG","BG is positive when G is above B.")]),
  ('Stable','Metacentre above G gives stable equilibrium.',[("<u>Stable:</u> M above G (GM &gt; 0). Weight and buoyancy form a restoring couple W × GM sin θ.","The body returns to its position.")]),
  ('Others','Now the unstable and neutral cases.',[("<u>Unstable:</u> M below G (GM &lt; 0). The couple is overturning and increases the tilt.",""),("<u>Neutral:</u> M coincides with G (GM = 0). No couple; the body stays in the new position.",""),("<div class='box'>GM &gt; 0 stable, GM &lt; 0 unstable, GM = 0 neutral &nbsp; (Ans.)</div>","")])],
 "win(-4,4,-4,4);frame();const a=0.25*Math.sin(k*2),R=(x,y)=>[x*Math.cos(a)-y*Math.sin(a),x*Math.sin(a)+y*Math.cos(a)],L=(p,q,col,w)=>ln2(p[0],p[1],q[0],q[1],col,w);const P=[R(-2.2,1),R(2.2,1),R(2.2,-1.4),R(-2.2,-1.4)];for(let i=0;i<4;i++)L(P[i],P[(i+1)%4],wire,4);ln2(-4,0,4,0,good,2);const G=R(0,0),M=R(0,1.8),B=[-3*a,-0.7];L(R(0,-1.4),R(0,2.6),mute,2);ln2(B[0],B[1],M[0],M[1],red,3);ln2(G[0],G[1],G[0],G[1]-1.3,ink,3);pt(G[0],G[1],ink,false,'G');pt(B[0],B[1],red,false,'B');pt(M[0],M[1],good,false,'M');")
add('bf24-laminar-pipe','Q5(a)','Q5(b)','Laminar flow in a circular pipe: velocity distribution',
 'The middle moves fastest; the wall does not move.','Oil pipelines and blood flow in thin vessels are laminar.',
 [('Concept','Consider a cylinder of fluid at radius r.',[("<u>Concept:</u> in laminar flow fluid moves in layers and τ = μ × velocity gradient. Take steady, fully developed flow in a pipe of radius R.",""),("Take a coaxial cylinder of radius r and length L with pressures p<sub>1</sub>, p<sub>2</sub>.","")]),
  ('Balance','Pressure force balances the shear force.',[("(p<sub>1</sub> − p<sub>2</sub>) πr² = τ (2πrL)","No acceleration."),("τ = ${f('Δp r','2L')}, &nbsp; also τ = −μ ${f('du','dr')}","u decreases as r increases.")]),
  ('Integrate','Integrate with zero velocity at the wall.',[("du = −${f('Δp','2μL')} r dr","u = 0 at r = R (no slip)."),("<div class='box'>u = ${f('Δp','4μL')} (R² − r²) &nbsp; parabolic</div>",""),("u<sub>max</sub> = ${f('Δp R²','4μL')} at r = 0","So u = u_max (1 − r²/R²).")]),
  ('Discharge','Add the flow through thin rings.',[("Q = ∫<sub>0</sub><sup>R</sup> u 2πr dr = ${f('πΔp R⁴','8μL')}","Hagen-Poiseuille equation.")]),
  ('Average','Divide by the area.',[("V = ${f('Q','πR²')} = ${f('Δp R²','8μL')}",""),("<div class='box'>V = ${f('u<sub>max</sub>','2')} &nbsp; (Proved)</div>","")])],
 "win(-1,9,-3,3);frame();ln2(0,2,8,2,wire,5);ln2(0,-2,8,-2,wire,5);for(let y=-1.6;y<=1.6;y+=0.4){const u=1-y*y/4;ln2(1,y,1+4*u,y,good,2);pt((k*3*u+y+4)%8,y,red,false,'')}plot(x=>2*Math.sqrt(Math.max(0,1-(x-1)/4)),mute,2,false,1,5);plot(x=>-2*Math.sqrt(Math.max(0,1-(x-1)/4)),mute,2,false,1,5);")
add('bf24-dimensional-benefits','Q6(a)','Q6(c)','Dimensional analysis and its benefits',
 'Many variables collapse into a few groups.','Ship and aircraft models are tested using these groups.',
 [('Meaning','Define dimensional analysis.',[("<u>Dimensional analysis:</u> a method of relating the variables of a physical problem through their fundamental dimensions M, L and T.","It uses dimensional homogeneity: every term of a correct equation has the same dimensions.")]),
  ('Benefits','List the benefits.',[("(i) Reduces the number of variables into a few dimensionless groups.","Buckingham π theorem: n variables, m dimensions give n − m groups."),("(ii) Reduces the number of experiments, so saves time and cost.",""),("(iii) Helps to plan experiments and present results in general curves.",""),("(iv) Gives the laws of model testing (similarity) to predict prototype behaviour.",""),("(v) Checks dimensional correctness of equations and converts units.",""),("Limitation: it does not give the numerical constants; experiment is needed.","")])],
 "win(0,10,0,10);frame();['ρ','V','D','μ','Δp'].forEach((s,i)=>{const y=8.5-i*1.6,m=(Math.sin(k*2)+1)/2;const x=1+3.5*m,yy=y+(5.3-y)*m*0.8;pt(x,yy,wire,false,s)});ln2(5.5,5.3,6.8,5.3,mute,3);pt(8,6,red,false,'Re');pt(8,4.4,good,false,'Eu');")
add('bf24-dimensionless-numbers','Q6(b)','Q6(c)','Physical meaning of five dimensionless numbers',
 'Each number compares the inertia force with another force.','Engineers match these numbers between a model and the real structure.',
 [('Reynolds','Start with the Reynolds number.',[("(i) Reynolds number, Re = ${f('ρVL','μ')} = ${f('inertia force','viscous force')}","Decides laminar or turbulent flow; used for pipes and submerged bodies.")]),
  ('Froude','Next the Froude number.',[("(ii) Froude number, Fr = ${f('V','√(gL)')}; Fr² = ${f('inertia force','gravity force')}","Free surface flow: channels, weirs, ship waves. Fr < 1 subcritical, Fr > 1 supercritical.")]),
  ('Euler','Then the Euler number.',[("(iii) Euler number, Eu = ${f('Δp','ρV²')} = ${f('pressure force','inertia force')}","Pressure drop in pipes, valves; cavitation studies. Some books define V/√(Δp/ρ).")]),
  ('Mach','Then the Mach number.',[("(iv) Mach number, M = ${f('V','c')}; M² = ${f('inertia force','elastic force')}","Compressibility. M < 1 subsonic, M = 1 sonic, M > 1 supersonic.")]),
  ('Weber','Finally the Weber number.',[("(v) Weber number, We = ${f('ρV²L','σ')} = ${f('inertia force','surface tension force')}","Droplets, sprays, bubbles, very thin flow over weirs.")])],
 "win(0,10,0,10);frame();const i=Math.floor(k)%5,S=['Re','Fr','Eu','M','We'],O=['viscous','gravity','pressure','elastic','surface tension'];const a=2+0.8*Math.sin(k*5);ln2(5,5,5+a+1,5,good,8);ln2(5,5,5-a,5,red,8);pt(5,5,ink,false,S[i]);tx('green: inertia, red: '+O[i],14,28,ink,14);")
add('bf24-circular-channel','Q7(a)','Q7(a)','Most economical circular open channel',
 'The water depth changes; watch velocity and discharge.','Sewers and culverts are circular and run partly full.',
 [('Meaning','Define the most economical section.',[("<u>Most economical section:</u> the section that carries the maximum discharge for a given area, slope and roughness (or needs the least area and lining for a given discharge).","For a circular channel the diameter is fixed and the depth varies, so two conditions exist.")]),
  ('Geometry','Write area and wetted perimeter.',[("Let r = radius, θ = half angle of the wetted arc (radians).",""),("A = r²(θ − ${f('sin 2θ','2')}), &nbsp; P = 2rθ, &nbsp; d = r(1 − cos θ)","Chezy: V = C√(mi), m = A/P.")]),
  ('Velocity','Maximum velocity needs maximum hydraulic mean depth.',[("<b>(a) Maximum velocity:</b> ${f('d(A/P)','dθ')} = 0 ⇒ P ${f('dA','dθ')} = A ${f('dP','dθ')}",""),("2rθ · r²(1 − cos 2θ) = r²(θ − ${f('sin 2θ','2')}) · 2r ⇒ tan 2θ = 2θ",""),("2θ = 257.45°, θ = 128.73°, d = 1.626r = <b>0.81 D</b>, m = 0.30 D","Solved by trial and error.")]),
  ('Discharge','Maximum discharge needs maximum A cubed by P.',[("<b>(b) Maximum discharge:</b> Q = AC√(mi) ∝ √(A³/P) ⇒ 3P ${f('dA','dθ')} = A ${f('dP','dθ')}",""),("4θ − 6θ cos 2θ + sin 2θ = 0 ⇒ θ = 154°, d = 1.899r = <b>0.95 D</b>",""),("<div class='box'>Maximum velocity at d = 0.81 D; maximum discharge at d = 0.95 D &nbsp; (Ans.)</div>","With Chezy's formula.")])],
 "win(-4,4,-4,4);frame();const t=1.9+1.0*Math.sin(k),r=2.5;for(let i=0;i<60;i++){const a=i*Math.PI/30,b=a+Math.PI/30;ln2(r*Math.sin(a),-r*Math.cos(a),r*Math.sin(b),-r*Math.cos(b),wire,3)}for(let i=0;i<30;i++){const a=-t+i*t/15,b=a+t/15;ln2(r*Math.sin(a),-r*Math.cos(a),r*Math.sin(b),-r*Math.cos(b),good,7)}const y=-r*Math.cos(t),x=r*Math.sin(t);ln2(-x,y,x,y,good,3);pt(0,0,ink,false,'O');ln2(0,0,x,y,red,2,true);tx('depth = '+((1-Math.cos(t))/2).toFixed(2)+' D',14,28,ink,14);")

tail=src[src.index("def q(s): return"):]
for a,b in [("['math1']","['bfm']"),('head = (\'<div class="tag">Mathematics-I','head = (\'<div class="tag">Basic Fluid Mechanics'),("Mathematics-I April","Basic Fluid Mechanics October"),("AMIE Apr 2023","AMIE Oct 2024"),("April 2023","October 2024"),("[['apr2023', d['q']","[['2024', d['q']"),("'lessons/math1/' + d","'lessons/bfm/' + d"),("'lessons/math1/%s/lesson.html' % d","'lessons/bfm/%s/lesson.html' % d")]:
    tail=tail.replace(a,b)
exec(tail)

# template is from math1: point the back link at Fluid Mechanics
import glob
for p in glob.glob('lessons/bfm/bf24-*/lesson.html'):
    t=open(p,encoding='utf-8',newline='').read()
    open(p,'w',encoding='utf-8',newline='').write(t.replace('subjects/math1/index.html"','subjects/bfm/index.html"').replace('&larr; Mathematics-I lessons','&larr; Basic Fluid Mechanics lessons'))
