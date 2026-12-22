# Math-I Nov 2021, batch 1: Q1, Q2(a)(b). Run from repo root.
src=open('tools/build_apr2023_b2.py',encoding='utf-8').read()
exec(src[:src.index("lesson(folder=")].replace("['math1']['apr2023']","['math1']['nov2021']"))
def add(folder,q,topic,title,hint,real,steps,draw,**kw):
    lesson(folder=folder,q=q,topic=topic,title=title,also=[],hint=hint,real=real,
      steps=[(a,v,l,'g2(0,0)',a) for a,v,l in steps],draw="const k=performance.now()/1500;"+draw,**kw)

L2="win(-1,7,-2,6);frame();"
add('n21-derivative-wrt-arcsin','Q1(a)','Differentiation','Derivative of one inverse function with respect to another',
 'Both curves overlap for |x| < 1.','Changing the variable of measurement is common in instrument calibration.',
 [('Substitute','Put x equal to tan theta.',[("Let x = tan θ, |x| < 1","")]),
  ('Simplify','Both become two theta.',[("u = tan⁻¹(tan 2θ) = 2θ",""),("v = sin⁻¹(sin 2θ) = 2θ","")]),
  ('Result','Divide the derivatives.',[("<div class='box'>${f('du','dv')} = 1 &nbsp; (Ans.)</div>","For |x| > 1 the value is −1.")])],
 "win(-3,3,-2,2);frame();plot(x=>Math.atan(2*x/(1-x*x)),wire,5,false,-0.99,0.99);plot(x=>Math.asin(2*x/(1+x*x)),good,2,true,-3,3);tx('orange u, green v',14,28,ink,14);")
add('n21-mean-value-quadratic','Q1(b)','Mean value theorems','Mean Value Theorem for 3 + 2x − x² on (0, 1)',
 'The tangent at x = ½ is parallel to the chord.','Average rate equals instantaneous rate at some moment.',
 [('Statement','State the theorem.',[("If f is continuous on [a, b] and differentiable on (a, b), then f(b) − f(a) = (b − a) f′(c) for some c in (a, b)","")]),
  ('Test','Check the function.',[("f is a polynomial, so both conditions hold","")]),
  ('Find c','Solve for c.',[("f(0) = 3, f(1) = 4, f′(c) = 2 − 2c",""),("<div class='box'>2 − 2c = 1 ⇒ c = ${f('1','2')}, so the theorem is true &nbsp; (Ans.)</div>","")])],
 "win(-0.3,1.3,2.5,4.5);frame();plot(x=>3+2*x-x*x,wire,4,false,0,1);ln2(0,3,1,4,mute,2,true);ln2(0,3.25,1,4.25,good,3);pt(0.5,3.75,red,false,'c');")
add('n21-taylor-exp-sin','Q1(c)','Series','Taylor theorem for eˣ sin x',
 'The cubic stays close to the curve near zero.','Damped or growing vibrations are approximated this way.',
 [('Derivatives','Differentiate four times.',[("f = eˣ sin x, f′ = eˣ(sin x + cos x), f″ = 2eˣ cos x",""),("f‴ = 2eˣ(cos x − sin x), f⁽⁴⁾ = −4eˣ sin x","")]),
  ('At zero','Evaluate at zero.',[("f(0) = 0, f′(0) = 1, f″(0) = 2, f‴(0) = 2","")]),
  ('Taylor','Use Taylor theorem with remainder.',[("f(x) = f(0) + x f′(0) + ${f('x²','2!')} f″(0) + ${f('x³','3!')} f‴(0) + ${f('x⁴','4!')} f⁽⁴⁾(c)","0 < c < x."),("<div class='box'>eˣ sin x = x + x² + ${f('x³','3')} − ${f('x⁴','6')} e<sup>c</sup> sin c &nbsp; (Shown)</div>","")])],
 "win(-1.5,2,-1,7);frame();clipOn();plot(x=>Math.exp(x)*Math.sin(x),wire,5,false,-1.5,2);plot(x=>x+x*x+x**3/3,good,3,true,-1.5,2);c.restore();")
add('n21-leibnitz-cos-ln','Q2(a)','Successive differentiation','Leibnitz theorem for a cos(ln x) + b sin(ln x)',
 'The wave stretches out as x grows.','Such functions solve Euler-Cauchy equations in stress analysis.',
 [('First','Differentiate once.',[("x y<sub>1</sub> = −a sin(ln x) + b cos(ln x)","")]),
  ('Second','Differentiate again.',[("x² y<sub>2</sub> + x y<sub>1</sub> + y = 0","Multiply by x.")]),
  ('Leibnitz','Differentiate n times.',[("x²y<sub>n+2</sub> + 2nx y<sub>n+1</sub> + n(n − 1)y<sub>n</sub> + x y<sub>n+1</sub> + n y<sub>n</sub> + y<sub>n</sub> = 0",""),("<div class='box'>x²y<sub>n+2</sub> + (2n + 1)x y<sub>n+1</sub> + (n² + 1)y<sub>n</sub> = 0 &nbsp; (Ans.)</div>","So the required value is zero.")])],
 "win(0,12,-2,2);frame();const p=Math.sin(k);plot(x=>Math.cos(Math.log(x))+p*Math.sin(Math.log(x)),wire,4,false,0.1,12);tx('a = 1, b = '+p.toFixed(2),14,28,ink,14);")
add('n21-limit-ln','Q2(b)','Limits','Limit of 1/(x − 2) − 1/ln(x − 1)',
 'The curve passes through −½ at x = 2.','Two large quantities can differ by a small finite amount.',
 [('Rule','State the rule.',[("L’Hôpital: if ${f('f','g')} is ${f('0','0')} or ${f('∞','∞')}, then lim ${f('f','g')} = lim ${f('f′','g′')}, when the latter exists","")]),
  ('Combine','Put t equal to x minus two.',[("t = x − 2: L = lim ${f('ln(1 + t) − t','t ln(1 + t)')} &nbsp; (0/0)","")]),
  ('Apply','Differentiate twice.',[("= lim ${f('−t','(1 + t) ln(1 + t) + t')}",""),("<div class='box'>L = lim ${f('−1','ln(1 + t) + 2')} = −${f('1','2')} &nbsp; (Ans.)</div>","")])],
 "win(1.2,4,-1,0);frame();plot(x=>1/(x-2)-1/Math.log(x-1),wire,4,false,1.3,1.995);plot(x=>1/(x-2)-1/Math.log(x-1),wire,4,false,2.005,4);pt(2,-0.5,good,true,'-1/2');")
tail=src[src.index("def q(s): return"):]
tail=tail.replace("AMIE Apr 2023","AMIE Nov 2021").replace("April 2023","November 2021").replace("[['apr2023', d['q']","[['nov2021', d['q']")
exec(tail)
