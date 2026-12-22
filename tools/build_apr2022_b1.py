# Math-I Apr 2022, batch 1: Q1(a)(b)(c), Q2(b)(c), Q3(c). Run from repo root.
src=open('tools/build_apr2023_b2.py',encoding='utf-8').read()
exec(src[:src.index("lesson(folder=")].replace("['math1']['apr2023']","['math1']['apr2022']"))
def add(folder,q,topic,title,hint,real,steps,draw,**kw):
    lesson(folder=folder,q=q,topic=topic,title=title,also=[],hint=hint,real=real,
      steps=[(a,v,l,'g2(0,0)',a) for a,v,l in steps],draw="const k=performance.now()/1500;"+draw,**kw)

add('a22-mean-value','Q1(a)','Mean value theorems','Mean Value Theorem for x − 1/x on [3, 4]',
 'The tangent at c is parallel to the chord.','Average speed on a trip equals the actual speed at some instant.',
 [('Hypothesis','Check continuity and differentiability.',[("f(x) = x − ${f('1','x')} is continuous on [3, 4] and differentiable on (3, 4)","x = 0 is outside the interval."),("So the hypothesis is satisfied.","")]),
  ('Chord','Find the slope of the chord.',[("f(3) = ${f('8','3')}, f(4) = ${f('15','4')}",""),("${f('f(4) − f(3)','4 − 3')} = ${f('13','12')}","")]),
  ('Find c','Equate with the derivative.',[("f′(c) = 1 + ${f('1','c²')} = ${f('13','12')} ⇒ c² = 12",""),("<div class='box'>c = 2√3 ≈ 3.464, inside (3, 4) &nbsp; (Ans.)</div>","−2√3 is rejected.")])],
 "win(2.8,4.2,2.4,4);frame();const F=x=>x-1/x,d=2*Math.sqrt(3);plot(F,wire,4,false,3,4);ln2(3,F(3),4,F(4),mute,2,true);ln2(3,F(d)+(3-d)*13/12,4,F(d)+(4-d)*13/12,good,3);pt(d,F(d),red,false,'c');")

add('a22-streetlight-shadow','Q1(b)','Differentiation','Shadow of a man walking to a streetlight',
 'Similar triangles link the shadow to the distance.','Camera and lighting systems track moving shadows with related rates.',
 [('Relation','Use similar triangles.',[("Let x = distance from the light, s = shadow length. ${f('s','6')} = ${f('x + s','18')}","Same angle of the light ray."),("⇒ s = ${f('x','2')}","")]),
  ('Shadow','Differentiate with respect to time.',[("${f('dx','dt')} = −3 ft/s","Walking towards the light."),("(i) ${f('ds','dt')} = −1.5 ft/s: the shadow shortens at 1.5 ft/s","")]),
  ('Tip','Now the tip of the shadow.',[("Tip distance p = x + s = ${f('3x','2')}",""),("<div class='box'>(ii) ${f('dp','dt')} = −4.5 ft/s: the tip moves at 4.5 ft/s towards the light</div>","")])],
 "win(-2,32,-7,27);frame();const x=4+14*(1-(k/4)%1),p=1.5*x;ln2(0,0,31,0,mute,2);ln2(0,0,0,18,wire,5);ln2(x,0,x,6,good,5);ln2(0,18,p,0,red,2,true);ln2(x,0,p,0,ink,4);tx('x = '+x.toFixed(1)+'  s = '+(x/2).toFixed(1),14,28,ink,14);")

add('a22-series-sin-m-arcsin','Q1(c)','Series','Series of sin(m sin⁻¹x)',
 'More terms bring the series closer to the curve (m = 3).','Such series give multiple angle formulas.',
 [('Equation','Form a differential equation.',[("y = sin(m sin⁻¹x), y<sub>1</sub>√(1 − x²) = m cos(m sin⁻¹x)",""),("⇒ (1 − x²) y<sub>2</sub> − x y<sub>1</sub> + m² y = 0","Square, then differentiate.")]),
  ('Leibnitz','Differentiate n times and put x equal to zero.',[("(y<sub>n+2</sub>)<sub>0</sub> = (n² − m²)(y<sub>n</sub>)<sub>0</sub>","Leibnitz theorem."),("(y)<sub>0</sub> = 0, (y<sub>1</sub>)<sub>0</sub> = m, so even derivatives vanish","")]),
  ('Series','Use Maclaurin series.',[("<div class='box'>y = mx + ${f('m(1 − m²)','3!')}x³ + ${f('m(1 − m²)(9 − m²)','5!')}x⁵ + ${f('m(1 − m²)(9 − m²)(25 − m²)','7!')}x⁷ + …</div>","|x| ≤ 1.")])],
 "win(-1,1,-1.6,1.6);frame();clipOn();plot(x=>Math.sin(3*Math.asin(x)),wire,5,false,-1,1);const n=Math.floor(k)%2;plot(x=>n?3*x-4*x**3:3*x,good,3,true,-1,1);c.restore();tx((n+1)+' term(s)',14,28,good,14);")

add('a22-limit-tan-power','Q2(b)','Limits','Limit of (tan x) to the power π/2 − x',
 'The curve climbs back to 1 as x nears π/2.','Such limits show which of two competing effects wins.',
 [('Substitute','Change the variable.',[("Put t = ${f('π','2')} − x, t → 0⁺. L = lim (cot t)<sup>t</sup>","Form ∞⁰.")]),
  ('Logarithm','Take logarithm.',[("ln L = lim t ln cot t = lim ${f('ln cot t','1/t')}","Form ∞/∞."),("= lim ${f('t²','sin t cos t')} = 0","L’Hôpital rule.")]),
  ('Result','So the limit is one.',[("<div class='box'>L = e⁰ = 1 &nbsp; (Ans.)</div>","")])],
 "win(0,1.65,0.8,1.6);frame();const F=x=>Math.tan(x)**(Math.PI/2-x);plot(F,wire,4,false,0.5,1.569);const x=1.2+0.36*Math.sin(k);pt(x,F(x),red,false,'P');pt(Math.PI/2,1,good,true,'1');tx('value = '+F(x).toFixed(3),14,28,ink,14);")

add('a22-wave-equation','Q2(c)','Partial derivatives','y = f(x + ct) + φ(x − ct) and the wave equation',
 'Two pulses travel in opposite directions.','Vibrating strings and sound obey this equation.',
 [('In t','Differentiate twice with respect to t.',[("${f('∂y','∂t')} = c f′(x + ct) − c φ′(x − ct)","Chain rule."),("${f('∂²y','∂t²')} = c² [f″ + φ″] … (1)","")]),
  ('In x','Differentiate twice with respect to x.',[("${f('∂²y','∂x²')} = f″ + φ″ … (2)","")]),
  ('Result','Compare the two.',[("<div class='box'>${f('∂²y','∂t²')} = c² ${f('∂²y','∂x²')} &nbsp; (Shown)</div>","From (1) and (2).")])],
 "win(-6,6,-1,3);frame();const s=(k%4);plot(x=>Math.exp(-((x+s)**2))+Math.exp(-((x-s)**2)),wire,4,false,-6,6);")

add('a22-euler-arcsin','Q3(c)','Partial derivatives','Euler theorem with an inverse sine',
 'sin u grows like the square root of the scale.','Scaling rules let engineers predict a large system from a small model.',
 [('Statement','State Euler theorem.',[("Euler theorem: if z is homogeneous of degree n in x, y, then x ${f('∂z','∂x')} + y ${f('∂z','∂y')} = nz","")]),
  ('Degree','Find the degree.',[("z = sin u = ${f('x + y','√x + √y')}",""),("z(tx, ty) = t<sup>1/2</sup> z, so n = ${f('1','2')}","")]),
  ('Apply','Apply the theorem.',[("cos u (x ${f('∂u','∂x')} + y ${f('∂u','∂y')}) = ${f('1','2')} sin u","Chain rule."),("<div class='box'>x ${f('∂u','∂x')} + y ${f('∂u','∂y')} = ${f('1','2')} tan u &nbsp; (Ans.)</div>","Where cos u ≠ 0.")])],
 "win(0,4,0,2.5);frame();plot(t=>Math.sqrt(t),wire,4,false,0,4);const t=2+1.8*Math.sin(k);pt(t,Math.sqrt(t),red,false,'P');tx('scale t = '+t.toFixed(2)+' : sin u × '+Math.sqrt(t).toFixed(2),14,28,ink,14);")

tail=src[src.index("def q(s): return"):]
tail=tail.replace("AMIE Apr 2023","AMIE Apr 2022").replace("April 2023","April 2022").replace("[['apr2023', d['q']","[['apr2022', d['q']")
exec(tail)
