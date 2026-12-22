# Math-I Nov 2021, batch 2: Q2(c), Q3, Q4. Run from repo root.
src=open('tools/build_apr2023_b2.py',encoding='utf-8').read()
exec(src[:src.index("lesson(folder=")].replace("['math1']['apr2023']","['math1']['nov2021']"))
def add(folder,q,topic,title,hint,real,steps,draw,**kw):
    lesson(folder=folder,q=q,topic=topic,title=title,also=[],hint=hint,real=real,
      steps=[(a,v,l,'g2(0,0)',a) for a,v,l in steps],draw="const k=performance.now()/1500;"+draw,**kw)

W="win(-4,4,-4,4);frame();clipOn();"
add('n21-log-operator-square','Q2(c)','Partial derivatives','Square of the operator on ln(x³ + y³ + z³ − 3xyz)',
 'The result depends only on x + y + z.','Symmetric expressions like this simplify field calculations.',
 [('Factor','Factorise inside the logarithm.',[("x³ + y³ + z³ − 3xyz = (x + y + z)(x² + y² + z² − xy − yz − zx)","")]),
  ('Once','Apply the operator once.',[("Let D = ∂/∂x + ∂/∂y + ∂/∂z. Du = ${f('3(x² + y² + z² − xy − yz − zx)','x³ + y³ + z³ − 3xyz')}","The partial derivatives add to this."),("= ${f('3','x + y + z')}","")]),
  ('Twice','Apply it again.',[("<div class='box'>D²u = D(${f('3','x + y + z')}) = −${f('9','(x + y + z)²')} &nbsp; (Proved)</div>","Each of the three derivatives gives −3/(x + y + z)².")])],
 "win(0,6,-10,1);frame();clipOn();plot(s=>-9/(s*s),wire,4,false,0.9,6);c.restore();tx('D²u against s = x + y + z',14,28,ink,14);",
 note='The printed question is unclear in the scan. Check it against the hard copy.')
add('n21-touching-line-power','Q3(a)','Tangent & normal','Condition for a line to touch xᵐ/aᵐ + yᵐ/bᵐ = 1',
 'For m = 2 the curve is an ellipse and the line rolls round it.','Cam followers stay in contact along such tangent lines.',
 [('Tangent','Write the tangent at a point.',[("At (x₁, y₁): ${f('x x₁<sup>m−1</sup>','a<sup>m</sup>')} + ${f('y y₁<sup>m−1</sup>','b<sup>m</sup>')} = 1","")]),
  ('Compare','Compare with the given line.',[("a cos α = p (${f('x₁','a')})<sup>m−1</sup>, b sin α = p (${f('y₁','b')})<sup>m−1</sup>","Ratios of coefficients.")]),
  ('Eliminate','The point lies on the curve.',[("(${f('x₁','a')})<sup>m</sup> + (${f('y₁','b')})<sup>m</sup> = 1",""),("<div class='box'>(a cos α)<sup>m/(m−1)</sup> + (b sin α)<sup>m/(m−1)</sup> = p<sup>m/(m−1)</sup> &nbsp; (Ans.)</div>","m ≠ 1.")])],
 W+"const t=k,X=3*Math.cos(t),Y=2*Math.sin(t);for(let i=0;i<80;i++){const u=i*Math.PI/40,v=u+Math.PI/40;ln2(3*Math.cos(u),2*Math.sin(u),3*Math.cos(v),2*Math.sin(v),wire,3)}ln2(X-3*Math.sin(t),Y+2*Math.cos(t),X+3*Math.sin(t),Y-2*Math.cos(t),good,3);pt(X,Y,red,false,'P');c.restore();")
add('n21-curvature-ellipse','Q3(b)','Curvature & pedal equations','Radius of curvature of an ellipse at (0, 2)',
 'The dashed circle fits the top of the ellipse.','A road designer uses this radius to set safe speed on a bend.',
 [('Derivative','Differentiate the ellipse.',[("${f('2x','9')} + ${f('2y y<sub>1</sub>','4')} = 0 ⇒ y<sub>1</sub> = −${f('4x','9y')}, so y<sub>1</sub> = 0 at (0, 2)","")]),
  ('Second','Differentiate again at the point.',[("y<sub>2</sub> = −${f('4','9y')} = −${f('2','9')}","The term with x vanishes.")]),
  ('Radius','Use the formula.',[("<div class='box'>ρ = ${f('(1 + y<sub>1</sub>²)<sup>3/2</sup>','|y<sub>2</sub>|')} = ${f('9','2')} &nbsp; (Ans.)</div>","")])],
 "win(-5,5,-7,3);frame();clipOn();for(let i=0;i<80;i++){const u=i*Math.PI/40,v=u+Math.PI/40;ln2(3*Math.cos(u),2*Math.sin(u),3*Math.cos(v),2*Math.sin(v),wire,3);if(i%2==0)ln2(4.5*Math.cos(u),-2.5+4.5*Math.sin(u),4.5*Math.cos(v),-2.5+4.5*Math.sin(v),good,2)}pt(0,2,red,false,'P');c.restore();")
add('n21-euler-arctan','Q3(c)','Partial derivatives','Euler theorem with an inverse tangent',
 'tan u grows in proportion to the scale.','Scaling laws predict large systems from small models.',
 [('Degree','Identify the homogeneous function.',[("z = tan u = ${f('x² + y²','x + y')}, homogeneous of degree 1","")]),
  ('Euler','Apply Euler theorem.',[("x ${f('∂z','∂x')} + y ${f('∂z','∂y')} = z",""),("sec²u (x ${f('∂u','∂x')} + y ${f('∂u','∂y')}) = tan u","Chain rule.")]),
  ('Result','Simplify.',[("<div class='box'>x ${f('∂u','∂x')} + y ${f('∂u','∂y')} = sin u cos u = ${f('1','2')} sin 2u &nbsp; (Shown)</div>","")])],
 "win(0,4,0,4);frame();plot(t=>t,wire,4,false,0,4);const t=2+1.8*Math.sin(k);pt(t,t,red,false,'P');tx('scale '+t.toFixed(2)+' : tan u × '+t.toFixed(2),14,28,ink,14);")
add('n21-asymptotes-square','Q4(a)','Asymptotes','Asymptotes that form a square',
 'The four green lines make a square.','Limiting lines show the far field behaviour of a curve.',
 [('Directions','Look at the highest degree terms.',[("(x² − y²)² = 0 ⇒ y = ±x, each repeated","")]),
  ('Intercept','Put the line in the curve.',[("y = ±x + c: (x² − y²)² = (2cx + c²)², and 2(x² + y²) = 4x² + …",""),("4c² = 4 ⇒ c = ±1","Compare coefficients of x².")]),
  ('Square','Find the figure.',[("Asymptotes: y = x ± 1, y = −x ± 1",""),("<div class='box'>Vertices (±1, 0), (0, ±1); all sides √2 and at right angles: a square. (Shown)</div>","")])],
 W+"for(const [m,q] of [[1,1],[1,-1],[-1,1],[-1,-1]])plot(x=>m*x+q,good,2,true,-4,4);for(const e of [1,-1])for(const h of [1,-1])for(let t=-0.75;t<0.75;t+=0.03){const P=u=>{const r=Math.sqrt(2)/Math.cos(2*u);return [e*r*Math.cos(u),h*r*Math.sin(u)]};ln2(...P(t),...P(t+0.03),wire,3)}c.restore();")
add('n21-min-exponential','Q4(b)','Maxima & minima','Minimum of 4e²ˣ + 9e⁻²ˣ',
 'The lowest point of the curve has height 12.','Total cost with one rising and one falling part has such a minimum.',
 [('Derivative','Set the derivative to zero.',[("f′(x) = 8e<sup>2x</sup> − 18e<sup>−2x</sup> = 0 ⇒ e<sup>2x</sup> = ${f('3','2')}","")]),
  ('Test','Check the second derivative.',[("f″(x) = 16e<sup>2x</sup> + 36e<sup>−2x</sup> > 0, a minimum","")]),
  ('Value','Find the value.',[("<div class='box'>Minimum value 12 at x = ${f('1','2')} ln ${f('3','2')} &nbsp; (Ans.)</div>","4(3/2) + 9(2/3) = 12.")])],
 "win(-1,1.4,0,50);frame();clipOn();const F=x=>4*Math.exp(2*x)+9*Math.exp(-2*x);plot(F,wire,4,false,-1,1.4);c.restore();pt(0.2027,12,red,false,'12');")
add('n21-angle-polar-curves','Q4(c)','Tangent & normal','Angle between r² sin 2θ = a² and r² cos 2θ = b²',
 'The two curves cross at a right angle.','Flow lines and level lines in fluid flow cross like this.',
 [('First','Take logarithm and differentiate.',[("2 ln r + ln sin 2θ = 2 ln a ⇒ ${f('1','r')} ${f('dr','dθ')} = −cot 2θ",""),("tan φ₁ = −tan 2θ ⇒ φ₁ = π − 2θ","φ is the angle between radius and tangent.")]),
  ('Second','Do the same for the other curve.',[("${f('1','r')} ${f('dr','dθ')} = tan 2θ ⇒ φ₂ = ${f('π','2')} − 2θ","")]),
  ('Angle','Subtract.',[("<div class='box'>φ₁ − φ₂ = ${f('π','2')}: the curves cut at 90° &nbsp; (Ans.)</div>","")])],
 "win(0,4,0,4);frame();clipOn();plot(x=>1/x,wire,4,false,0.25,4);plot(x=>Math.sqrt(Math.max(0,x*x-2)),good,4,false,1.415,4);const X=Math.sqrt(1+Math.sqrt(2));pt(X,1/X,red,false,'90°');c.restore();")
tail=src[src.index("def q(s): return"):]
tail=tail.replace("AMIE Apr 2023","AMIE Nov 2021").replace("April 2023","November 2021").replace("[['apr2023', d['q']","[['nov2021', d['q']")
exec(tail)
