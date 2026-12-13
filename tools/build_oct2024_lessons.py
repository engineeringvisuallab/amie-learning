#!/usr/bin/env python3
"""October 2024 Mathematics-I lessons. Run from repo root, then tools/build_catalog.py."""
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'build_2026_lessons.py')).read()
ROOT = os.path.dirname(here)
# reuse template, lesson() and build() of the 2026 builder without building its lessons
exec(src[:src.index('# ---------------------------------------------------------------- Q1(a)')])
exec(src[src.index('def build(k):'):src.index('for k in L:\n    build(k)')])

def q(no, folder, marks, topic, title, real, win, fn, note, steps):
    """steps: list of (step title, [board lines], narration)"""
    sol = [["<div class='ttl'>Ans. to the Q. No. %s</div>" % no] + steps[0][1]] + [s[1] for s in steps[1:]]
    data = 'const SOL=%s;\nconst N=%s;\nconst T=%s;' % (json.dumps(sol), json.dumps([s[2] for s in steps]), json.dumps([s[0] for s in steps]))
    draw = 'win(%s);frame();clipOn();plot(x=>%s,wire,4,false);c.restore();tx("%s",14,28,ink,14);\n' % (win, fn, note)
    lesson(folder=folder, tag='AMIE Oct 2024 Q' + no, marks=marks, topic=topic, title=title, meta=title + '. AMIE Mathematics-I October 2024.',
           h1=title, real=real, hint='The graph belongs to the function in the question.', aria='Graph for ' + title, card=title, data=data, draw=draw)

q('1(a)', 'o24-continuity-joint', 7, 'Continuity', 'Continuity and differentiability at a joint, x = 1', 'two road pieces that meet: do they touch, and is the slope the same?',
 '0,2.2,-2,17', 'x<=0?NaN:x<=1?5*x-1:4*x*x', 'y = 5x-1, then y = 4x^2', [
 ('The question', ['f(x) = 5x &minus; 1 (0 &lt; x &le; 1), 4x&sup2; (1 &lt; x &le; 2). Test at x = 1.'], 'We test two things at x equals one: do the pieces meet, and do their slopes agree.'),
 ('Continuity', ['f(1) = 4', 'LHL = 5(1) &minus; 1 = 4, &nbsp; RHL = 4(1)&sup2; = 4', 'LHL = RHL = f(1), so f is <b>continuous</b> at x = 1.'], 'The value, the left limit and the right limit are all four. So the pieces meet.'),
 ('Differentiability', ['Lf&prime;(1) = lim<sub>h&rarr;0&minus;</sub> [5(1+h) &minus; 1 &minus; 4]/h = 5', 'Rf&prime;(1) = lim<sub>h&rarr;0+</sub> [4(1+h)&sup2; &minus; 4]/h = 8'], 'The slope from the left is five. From the right it is eight.'),
 ('Answer', ['<div class="box">f is continuous but <b>not differentiable</b> at x = 1.</div>', 'Graph: line from (0, &minus;1) to (1, 4), then parabola from (1, 4) to (2, 16).'], 'The slopes differ, so there is a corner. Continuous, but not differentiable.')])
q('1(b)', 'o24-leibnitz-xcoslog', 7, 'Successive differentiation', "Leibnitz's theorem for y = x cos(ln x)", 'an oscillation that slows down on a log scale; one rule links all its derivatives.',
 '0,12,-12,12', 'x>0?x*Math.cos(Math.log(x)):NaN', 'y = x cos(ln x)', [
 ('Theorem', ["<u>Leibnitz:</u> (uv)<sub>n</sub> = u<sub>n</sub>v + <sup>n</sup>C<sub>1</sub>u<sub>n&minus;1</sub>v<sub>1</sub> + &hellip; + uv<sub>n</sub>", 'y = x cos(ln x)'], "Leibnitz's theorem gives the n th derivative of a product. State it first."),
 ('First derivative', ['y<sub>1</sub> = cos(ln x) &minus; sin(ln x)', 'x y<sub>1</sub> = y &minus; x sin(ln x)'], 'Differentiate once and multiply by x.'),
 ('Second derivative', ['y<sub>1</sub> + x y<sub>2</sub> = y<sub>1</sub> &minus; sin(ln x) &minus; cos(ln x)', 'x&sup2;y<sub>2</sub> = &minus;x sin(ln x) &minus; y = x y<sub>1</sub> &minus; 2y', 'x&sup2;y<sub>2</sub> &minus; x y<sub>1</sub> + 2y = 0'], 'Differentiate again and remove the sine. We get a neat equation.'),
 ('Apply n times', ['x&sup2;y<sub>n+2</sub> + 2nx y<sub>n+1</sub> + n(n&minus;1)y<sub>n</sub> &minus; x y<sub>n+1</sub> &minus; n y<sub>n</sub> + 2y<sub>n</sub> = 0', '<div class="box">x&sup2;y<sub>n+2</sub> + (2n&minus;1)x y<sub>n+1</sub> + (n&sup2;&minus;2n+2)y<sub>n</sub> = <b>0</b></div>'], 'Apply the theorem to every term and collect. The asked expression is zero.')])
q('1(c)', 'o24-log-derivative', 6, 'Differentiation', 'dy/dx when x^y = e^(x - y)', 'unknown in the power: taking logs brings it down.',
 '0.5,8,-1,4', 'x>0.45?x/(1+Math.log(x)):NaN', 'y = x / (1 + ln x)', [
 ('Take logs', ['x<sup>y</sup> = e<sup>x&minus;y</sup>', 'y ln x = x &minus; y'], 'The unknown is in the power, so take the natural log of both sides.'),
 ('Solve for y', ['y(1 + ln x) = x', 'y = x / (1 + ln x)'], 'Collect y on one side.'),
 ('Differentiate', ['dy/dx = [(1 + ln x) &minus; x(1/x)] / (1 + ln x)&sup2;', '<div class="box">dy/dx = <b>ln x / (1 + ln x)&sup2;</b></div>'], 'Use the quotient rule. The answer is log x over one plus log x, squared.')])
q('2(a)', 'o24-rolle-exp', 7, 'Mean value theorems', "Verify Rolle's theorem for x(x+3)e^(-x/2)", 'a path that starts and ends at ground level must be flat somewhere between.',
 '-3.5,1,-11,3', 'x*(x+3)*Math.exp(-x/2)', 'flat point at x = -2', [
 ('Conditions', ['f(x) = x(x+3)e<sup>&minus;x/2</sup> on [&minus;3, 0]', 'A polynomial times an exponential: continuous on [&minus;3, 0], differentiable on (&minus;3, 0).'], 'First check that the curve is continuous and smooth.'),
 ('Equal ends', ['f(&minus;3) = 0, &nbsp; f(0) = 0'], 'Both ends have height zero.'),
 ('Find c', ['f&prime;(x) = &minus;&frac12; e<sup>&minus;x/2</sup>(x&sup2; &minus; x &minus; 6)', 'f&prime;(c) = 0 &rArr; (c &minus; 3)(c + 2) = 0', 'c = &minus;2 or 3'], 'Set the derivative to zero and factorise.'),
 ('Answer', ['<div class="box">c = <b>&minus;2</b> lies in (&minus;3, 0). Rolle&rsquo;s theorem is verified.</div>'], 'Only minus two is inside the interval. The theorem is verified.')])
q('2(b)', 'o24-series-sin', 7, 'Series', 'Expand sin(pi/4 + x) in powers of x', 'a calculator builds a sine from simple powers.',
 '-4,4,-2,2', 'Math.sin(Math.PI/4+x)', 'y = sin(pi/4 + x)', [
 ('Maclaurin', ['f(x) = f(0) + x f&prime;(0) + x&sup2;f&Prime;(0)/2! + &hellip;', 'f(x) = sin(&pi;/4 + x)'], "Use Maclaurin's series about x equals zero."),
 ('Values at 0', ['f(0) = 1/&radic;2, &nbsp; f&prime;(0) = 1/&radic;2', 'f&Prime;(0) = &minus;1/&radic;2, &nbsp; f&#8244;(0) = &minus;1/&radic;2, &nbsp; f<sup>iv</sup>(0) = 1/&radic;2'], 'The values repeat: plus, plus, minus, minus.'),
 ('Answer', ['<div class="box">sin(&pi;/4 + x) = (1/&radic;2)(1 + x &minus; x&sup2;/2! &minus; x&sup3;/3! + x<sup>4</sup>/4! + &hellip;)</div>'], 'Put the values into the series.')])
q('2(c)', 'o24-limit-xlnsin', 6, 'Limits', 'Limit of x ln(sin x) as x tends to 0', 'one factor shrinks to zero while the other grows: which wins?',
 '0,3,-1,0.5', 'x>0?x*Math.log(Math.sin(x)):NaN', 'y = x ln(sin x)', [
 ('Form', ['L = lim<sub>x&rarr;0+</sub> x ln sin x &nbsp; (0 &times; &infin;)', 'L = lim ln sin x / (1/x) &nbsp; (&infin;/&infin;)'], 'Rewrite the product as a fraction. The limit is taken from the right, where sine is positive.'),
 ("L'Hopital", ['L = lim cot x / (&minus;1/x&sup2;)', 'L = &minus;lim x &middot; (x / sin x) &middot; cos x'], "Differentiate top and bottom, then rearrange."),
 ('Answer', ['L = &minus;(0)(1)(1)', '<div class="box">L = <b>0</b></div>'], 'x goes to zero and the other factors go to one. The limit is zero.')])

# ---------------------------------------------------------------- helpers for richer answer-script lines (same look as eq/f/TH in the lesson template)
def fr(a, b): return '<span class="fr"><span>%s</span><span>%s</span></span>' % (a, b)
def eq(t, n=None): return '<div class="eq">%s%s</div>' % (t, '<span class="no">(%s)</span>' % n if n else '')
def pd(a, b): return fr('&part;' + a, '&part;' + b)
def box(t): return '<div class="box">%s</div>' % t
TH, IM = '&there4;', '&rArr;'

def q2(no, folder, marks, topic, title, real, draw, hint, aria, steps):
    """Like q(), but with your own canvas drawing code (draw = JS string) instead of a single plotted function."""
    sol = [["<div class='ttl'>Ans. to the Q. No. %s</div>" % no] + steps[0][1]] + [s[1] for s in steps[1:]]
    data = 'const SOL=%s;\nconst N=%s;\nconst T=%s;' % (json.dumps(sol), json.dumps([s[2] for s in steps]), json.dumps([s[0] for s in steps]))
    lesson(folder=folder, tag='AMIE Oct 2024 Q' + no, marks=marks, topic=topic, title=title, meta=title + '. AMIE Mathematics-I October 2024.',
           h1=title, real=real, hint=hint, aria=aria, card=title, data=data, draw=draw)

# ---------------------------------------------------------------- Q3(b)
q2('3(b)', 'o24-euler-atan', 7, 'Partial derivatives', "Euler's theorem for u = tan&#8315;&sup1;[(x&sup3; + y&sup3;)/(x + y)]",
 'a plan scaled up by a factor t: if every length grows t times and the quantity grows t&sup2; times, it is homogeneous of degree 2. Euler&rsquo;s theorem turns this scaling rule into one neat equation.',
 'const g=0.567,t0=1.5;win(0,3,-0.6,5.4);frame();clipOn();plot(t=>g*t*t,wire,4,false);ln2(0.75,0,3,g*t0*t0+2*g*t0*(3-t0),red,2,true);pt(t0,g*t0*t0,red,false);c.restore();tx("tan u along one ray from the origin: f = g t\\u00b2",14,28,ink,13);tx("dashed: tangent at t = 1.5, it meets the axis at t/2",14,48,mute,13);\n',
 'The curve shows tan u along one ray from the origin (g is fixed by the direction of the ray). Double the scale t and the height becomes four times.', 'Graph of tan u growing like t squared along a ray',
 [('Euler and the aim', ["<u>Euler&rsquo;s theorem:</u> If f(x, y) is a homogeneous function of degree n, then", eq('x ' + pd('f', 'x') + ' + y ' + pd('f', 'y') + ' = n f'),
    "<u>Given:</u> u = tan<sup>&minus;1</sup>" + fr('x&sup3; + y&sup3;', 'x + y') + ".", "<u>To show:</u> x " + pd('u', 'x') + " + y " + pd('u', 'y') + " = sin 2u."],
   'Welcome. Some quantities scale in a pattern: make every size t times bigger, and the value becomes t to the power n times bigger. Such a function is called homogeneous of degree n, and Euler has a shortcut for it. Our function is u equals inverse tangent of x cubed plus y cubed, over x plus y. We must show that x times u x, plus y times u y, equals sine two u.'),
  ('z = tan u is homogeneous', ["<u>Solution:</u> u itself is an inverse tangent, so it is not homogeneous. Let", eq('z = tan u = ' + fr('x&sup3; + y&sup3;', 'x + y'), 1),
    "Replacing x by tx and y by ty,", eq('z(tx, ty) = ' + fr('t&sup3;x&sup3; + t&sup3;y&sup3;', 'tx + ty') + ' = t&sup2; ' + fr('x&sup3; + y&sup3;', 'x + y') + ' = t&sup2; z'),
    TH + " z is a homogeneous function of degree 2."],
   'Step one. Careful: u is an inverse tangent, so u itself is not homogeneous. But tan u is a fraction. Call it z. Replace x by t x and y by t y. On top we get t cubed times x cubed plus y cubed. At the bottom we get t times x plus y. So z becomes t squared times z. In the picture, doubling the scale lifts the curve four times. So z is homogeneous of degree two.'),
  ('Apply Euler to z', ["By Euler&rsquo;s theorem for z, with n = 2,", eq('x ' + pd('z', 'x') + ' + y ' + pd('z', 'y') + ' = 2z', 2)],
   'Step two. Now Euler\'s theorem applies to z with n equal to two. So x times z x, plus y times z y, equals two z. In the picture, this sum is the scale t times the slope along the ray. The tangent line meets the axis at half of t, and that is exactly why t times the slope equals two times the height.'),
  ('Change from z to u', ["Since z = tan u, by the chain rule", eq(pd('z', 'x') + ' = sec&sup2;u ' + pd('u', 'x') + ', &nbsp; ' + pd('z', 'y') + ' = sec&sup2;u ' + pd('u', 'y'), 3),
    "Putting (3) in (2),", eq('sec&sup2;u ( x ' + pd('u', 'x') + ' + y ' + pd('u', 'y') + ' ) = 2 tan u', 4)],
   'Step three. We want u, not z. Since z is tan u, the chain rule gives z x equals secant squared u times u x, and the same for y. Put these into the last equation. Secant squared u is a common factor: secant squared u, times x u x plus y u y, equals two tan u.'),
  ('Answer', ["From (4),", eq('x ' + pd('u', 'x') + ' + y ' + pd('u', 'y') + ' = 2 tan u cos&sup2;u = 2 sin u cos u'),
    box('x ' + pd('u', 'x') + ' + y ' + pd('u', 'y') + ' = <b>sin 2u</b> &nbsp; Proved.')],
   'Step four. Divide by secant squared u, which is the same as multiplying by cosine squared u. Two tan u cosine squared u becomes two sine u cosine u, and that is sine two u. So x u x plus y u y equals sine two u. Proved.')])

# ---------------------------------------------------------------- Q3(c)
q2('3(c)', 'o24-max-min-cubic', 6, 'Maxima & minima', 'Maximum, minimum, concavity and inflection of x&sup3; &minus; 3x&sup2; + x &minus; 2',
 'a road over a hilltop and a dip: the top, the bottom, and the spot where the road changes from bending down to bending up.',
 'const F=x=>x*x*x-3*x*x+x-2,xm=1-Math.sqrt(6)/3,xn=1+Math.sqrt(6)/3;win(-0.8,3.2,-5.6,1.6);frame();clipOn();plot(F,red,4,false,W.x0,1);plot(F,good,4,false,1,W.x1);ln2(xm-.45,F(xm),xm+.45,F(xm),mute,2,true);ln2(xn-.45,F(xn),xn+.45,F(xn),mute,2,true);pt(xm,F(xm),ink,false,"max");pt(xn,F(xn),ink,false,"min");pt(1,-3,ink,true,"inflection");c.restore();tx("y = x\\u00b3 \\u2212 3x\\u00b2 + x \\u2212 2",14,28,ink,14);tx("red: concave down (x < 1)   green: concave up (x > 1)",14,48,mute,12);\n',
 'Red part bends down, green part bends up. The dashed lines are the flat tangents at the top and the bottom.', 'Graph of a cubic with a maximum, a minimum and an inflection point',
 [('Given and plan', ["<u>Given:</u> f(x) = x&sup3; &minus; 3x&sup2; + x &minus; 2.", "<u>To find:</u> the maximum and minimum values, the concavity, and the point of inflection."],
   'Welcome. Imagine driving along a road shaped like this curve. It climbs to a hilltop, dips to a valley, and somewhere between them the bend changes from facing down to facing up. Our job is to find the top, the bottom, and that changeover point, for f of x equals x cubed minus three x squared plus x minus two.'),
  ('Flat points: slope zero', ["<u>Solution:</u>", eq('f&prime;(x) = 3x&sup2; &minus; 6x + 1', 1), "For maximum or minimum, f&prime;(x) = 0:", eq('3x&sup2; &minus; 6x + 1 = 0', 2),
    eq('x = ' + fr('6 &plusmn; &radic;24', '6') + ' = 1 &plusmn; ' + fr('&radic;6', '3')), "x<sub>1</sub> = 1 &minus; &radic;6/3 &asymp; 0.184, &nbsp; x<sub>2</sub> = 1 + &radic;6/3 &asymp; 1.816"],
   'Step one. At a hilltop or a valley the road is flat, so the slope is zero. The derivative is three x squared minus six x plus one. Put it equal to zero and use the quadratic formula. We get x equals one plus or minus root six over three, about zero point one eight and one point eight two.'),
  ('Second derivative test', [eq('f&Prime;(x) = 6x &minus; 6 = 6(x &minus; 1)', 3),
    "At x<sub>1</sub>: f&Prime; = 6(&minus;&radic;6/3) = &minus;2&radic;6 &lt; 0 &nbsp;" + IM + " <b>maximum</b>.", "At x<sub>2</sub>: f&Prime; = 6(&radic;6/3) = 2&radic;6 &gt; 0 &nbsp;" + IM + " <b>minimum</b>."],
   'Step two. To decide which is which, look at the second derivative, six times x minus one. At the smaller value, x minus one is negative, so the road bends down: a maximum. At the larger value it is positive, so the road bends up: a minimum.'),
  ('The maximum and minimum values', ["Put x = 1 + h:", eq('f = (1 + h)&sup3; &minus; 3(1 + h)&sup2; + (1 + h) &minus; 2 = h&sup3; &minus; 2h &minus; 3', 4),
    "At the flat points h = &plusmn;&radic;6/3, so h&sup2; = 2/3, and", eq('f = h(h&sup2; &minus; 2) &minus; 3 = &minus;' + fr('4', '3') + ' h &minus; 3'),
    "Maximum (h = &minus;&radic;6/3): f = &minus;3 + " + fr('4&radic;6', '9') + " &asymp; &minus;1.911", "Minimum (h = +&radic;6/3): f = &minus;3 &minus; " + fr('4&radic;6', '9') + " &asymp; &minus;4.089"],
   'Step three. Now the heights. Write x as one plus h, and the function becomes h cubed minus two h minus three. At the flat points h squared is two thirds, so f equals minus four thirds h, minus three. For the maximum, f is minus three plus four root six over nine, about minus one point nine one one. For the minimum, minus three minus four root six over nine, about minus four point zero eight nine.'),
  ('Concavity', ["From (3), f&Prime;(x) = 6(x &minus; 1):", "for x &lt; 1, f&Prime;(x) &lt; 0 &nbsp;" + IM + " the curve is <b>concave downward</b>;", "for x &gt; 1, f&Prime;(x) &gt; 0 &nbsp;" + IM + " the curve is <b>concave upward</b>."],
   'Step four. Concavity. The second derivative, six times x minus one, is negative when x is less than one, so the curve is concave downward there. For x greater than one it is positive, so the curve is concave upward.'),
  ('Point of inflection', ["f&Prime;(x) = 0 at x = 1, and f&Prime; changes sign there (also f&#8244;(x) = 6 &ne; 0).", "f(1) = 1 &minus; 3 + 1 &minus; 2 = &minus;3.",
    box('Max. value = <b>&minus;3 + 4&radic;6/9 &asymp; &minus;1.911</b> at x = 1 &minus; &radic;6/3;<br>min. value = <b>&minus;3 &minus; 4&radic;6/9 &asymp; &minus;4.089</b> at x = 1 + &radic;6/3;<br>concave down for x &lt; 1, concave up for x &gt; 1;<br>point of inflection <b>(1, &minus;3)</b>.')],
   'Step five. At x equals one the second derivative is zero, and it changes sign, so the bend flips. That is the point of inflection. The height there is f of one, which is minus three. So the inflection point is one, minus three.')])

# ---------------------------------------------------------------- Q4(a)
q2('4(a)', 'o24-orthogonal-conics', 7, 'Tangent & normal', 'Condition for ax&sup2; + by&sup2; = 1 and a<sub>1</sub>x&sup2; + b<sub>1</sub>y&sup2; = 1 to cut orthogonally',
 'two roads crossing at a perfect crossroads: &ldquo;cut orthogonally&rdquo; means that where the curves cross, their tangent lines are at 90&deg;.',
 'win(-8.5,8.5,-6.47,6.47);frame();clipOn();function pl(fx,fy,a,b,col,w){c.strokeStyle=col;c.lineWidth=w;c.setLineDash([]);c.beginPath();for(let i=0;i<=300;i++){const s=a+(b-a)*i/300;i?c.lineTo(GX(fx(s)),GY(fy(s))):c.moveTo(GX(fx(s)),GY(fy(s)))}c.stroke()}\n'
 'pl(s=>5*Math.cos(s),s=>3*Math.sin(s),0,2*Math.PI,wire,3.5);pl(s=>Math.sqrt(10)*Math.cosh(s),s=>Math.sqrt(6)*Math.sinh(s),-2.2,2.2,red,3.5);pl(s=>-Math.sqrt(10)*Math.cosh(s),s=>Math.sqrt(6)*Math.sinh(s),-2.2,2.2,red,3.5);\n'
 'const X1=Math.sqrt(15.625),Y1=Math.sqrt(3.375),m1=-9*X1/(25*Y1),m2=0.6*X1/Y1;ln2(X1-2.2,Y1-2.2*m1,X1+2.2,Y1+2.2*m1,wire,2,true);ln2(X1-1.2,Y1-1.2*m2,X1+1.6,Y1+1.6*m2,red,2,true);pt(X1,Y1,ink,false,"P");pt(4,0,good,false,"F");pt(-4,0,good,false);c.restore();\n'
 'tx("ellipse x\\u00b2/25 + y\\u00b2/9 = 1   (a = 1/25, b = 1/9)",14,28,wire,12);tx("hyperbola x\\u00b2/10 \\u2212 y\\u00b2/6 = 1   (a1 = 1/10, b1 = \\u22121/6)",14,48,red,12);tx("tangents at P: m1 \\u00d7 m2 = "+(m1*m2).toFixed(3),14,68,ink,12);\n',
 'An ellipse and a hyperbola with the same foci F. At the crossing point P the two dashed tangents meet at a right angle.', 'An ellipse and a hyperbola crossing at right angles',
 [('The question', ["<u>Given:</u> the curves", eq('ax&sup2; + by&sup2; = 1', 1), eq('a<sub>1</sub>x&sup2; + b<sub>1</sub>y&sup2; = 1', 2), "<u>To find:</u> the condition that they cut orthogonally."],
   'Welcome. Two curves cut orthogonally when, at every point where they cross, their tangent lines are at right angles, like two roads at a perfect crossroads. Here are our two curves, a x squared plus b y squared equals one, and a one x squared plus b one y squared equals one. We must find the condition on the four constants. Look at the picture: an ellipse and a hyperbola, crossing at four points.'),
  ('Subtract the equations', ["<u>Solution:</u> Let the curves meet at P(x<sub>1</sub>, y<sub>1</sub>). Then P satisfies (1) and (2). Subtracting,", eq('(a &minus; a<sub>1</sub>)x<sub>1</sub>&sup2; + (b &minus; b<sub>1</sub>)y<sub>1</sub>&sup2; = 0', 3)],
   'Step one. Let the curves meet at the point P, x one, y one. Then P satisfies both equations. Subtracting the second from the first removes the one, and we get a minus a one, times x one squared, plus b minus b one, times y one squared, equals zero. Keep this as equation three.'),
  ('The two slopes', ["Differentiating (1) w.r.t. x: &nbsp; 2ax + 2by " + fr('dy', 'dx') + " = 0.", eq('m<sub>1</sub> = ' + fr('dy', 'dx') + ' at P = &minus;' + fr('a x<sub>1</sub>', 'b y<sub>1</sub>'), 4),
    "Similarly, from (2),", eq('m<sub>2</sub> = &minus;' + fr('a<sub>1</sub> x<sub>1</sub>', 'b<sub>1</sub> y<sub>1</sub>'), 5)],
   'Step two. Slopes. Differentiate the first curve: two a x plus two b y times d y by d x equals zero, so the slope at P is minus a x one over b y one. In the same way, the second curve has slope minus a one x one over b one y one.'),
  ('Right angle: product of slopes', ["For orthogonal intersection, m<sub>1</sub> m<sub>2</sub> = &minus;1. From (4) and (5),", eq(fr('a a<sub>1</sub> x<sub>1</sub>&sup2;', 'b b<sub>1</sub> y<sub>1</sub>&sup2;') + ' = &minus;1'),
    eq('a a<sub>1</sub> x<sub>1</sub>&sup2; + b b<sub>1</sub> y<sub>1</sub>&sup2; = 0', 6)],
   'Step three. At right angles means the product of the two slopes is minus one. Multiply them and clear the fractions: a a one x one squared, plus b b one y one squared, equals zero. This is equation six.'),
  ('Eliminate x1 and y1', ["From (3) and (6),", eq(fr('x<sub>1</sub>&sup2;', 'y<sub>1</sub>&sup2;') + ' = &minus;' + fr('b &minus; b<sub>1</sub>', 'a &minus; a<sub>1</sub>') + ' = &minus;' + fr('b b<sub>1</sub>', 'a a<sub>1</sub>')),
    eq('a a<sub>1</sub>(b &minus; b<sub>1</sub>) = b b<sub>1</sub>(a &minus; a<sub>1</sub>)'), "Dividing by a a<sub>1</sub> b b<sub>1</sub>,", eq(fr('b &minus; b<sub>1</sub>', 'b b<sub>1</sub>') + ' = ' + fr('a &minus; a<sub>1</sub>', 'a a<sub>1</sub>') + ' &nbsp;' + IM + ' &nbsp; ' + fr('1', 'b<sub>1</sub>') + ' &minus; ' + fr('1', 'b') + ' = ' + fr('1', 'a<sub>1</sub>') + ' &minus; ' + fr('1', 'a'))],
   'Step four. Equations three and six both give the ratio x one squared over y one squared. Equate the two ratios and cross-multiply. Divide everything by a a one b b one, and the condition appears.'),
  ('Answer', [box('<b>' + fr('1', 'a') + ' &minus; ' + fr('1', 'b') + ' = ' + fr('1', 'a<sub>1</sub>') + ' &minus; ' + fr('1', 'b<sub>1</sub>') + '</b>'),
    "Check with the figure: ellipse 25 &minus; 9 = 16; hyperbola 10 + 6 = 16. (Both have foci (&plusmn;4, 0).)"],
   'Step five. So the condition is one over a minus one over b equals one over a one minus one over b one. In our picture the ellipse gives twenty five minus nine, sixteen. The hyperbola gives ten plus six, also sixteen. They share the same foci, and the tangents meet at ninety degrees.')])

# ---------------------------------------------------------------- Q4(b)
q2('4(b)', 'o24-cardioid-curvature', 7, 'Curvature & pedal equations', 'Radius of curvature of the cardioid r = a(1 &minus; cos &theta;)',
 'a road shaped like a heart: at each point the circle that hugs the bend has a radius, the radius of curvature. A tight bend gives a small circle, a gentle bend a big one.',
 'const a=1,R=t=>a*(1-Math.cos(t)),P=t=>[R(t)*Math.cos(t),R(t)*Math.sin(t)];win(-3.5,1.4,-1.8642,1.8642);frame();clipOn();\n'
 'c.strokeStyle=wire;c.lineWidth=4;c.setLineDash([]);c.beginPath();for(let i=0;i<=360;i++){const p=P(i*Math.PI/180);i?c.lineTo(GX(p[0]),GY(p[1])):c.moveTo(GX(p[0]),GY(p[1]))}c.stroke();\n'
 'const th=Math.PI+1.5*Math.sin(performance.now()/1500),h=1e-3,p0=P(th),pa=P(th+h),pb=P(th-h),d1=[(pa[0]-pb[0])/(2*h),(pa[1]-pb[1])/(2*h)],d2=[(pa[0]-2*p0[0]+pb[0])/(h*h),(pa[1]-2*p0[1]+pb[1])/(h*h)];\n'
 'const cz=d1[0]*d2[1]-d1[1]*d2[0],sp=Math.hypot(d1[0],d1[1]),rho=sp*sp*sp/Math.abs(cz),sg=Math.sign(cz),cx=p0[0]-d1[1]/sp*sg*rho,cy=p0[1]+d1[0]/sp*sg*rho;\n'
 'c.strokeStyle=red;c.lineWidth=2.5;c.beginPath();c.arc(GX(cx),GY(cy),rho*gw/(W.x1-W.x0),0,7);c.stroke();ln2(p0[0],p0[1],cx,cy,red,2,true);pt(cx,cy,red,true);pt(p0[0],p0[1],ink,false,"P");pt(0,0,mute,false,"O");c.restore();\n'
 'tx("r = "+R(th).toFixed(2)+" a    rho (circle) = "+rho.toFixed(3)+" a",14,28,ink,13);tx("formula (2/3)\\u221a(2ar) = "+(2/3*Math.sqrt(2*a*R(th))).toFixed(3)+" a",14,48,red,13);\n',
 'P moves along the cardioid (a = 1). The red circle hugs the curve at P. Its radius from the picture equals the radius from the formula.', 'A cardioid with its circle of curvature at a moving point',
 [('Formula and aim', ["<u>Given:</u> the cardioid r = a(1 &minus; cos&theta;).", "<u>To show:</u> &rho; = (2/3)&radic;(2ar).",
    "<u>Formula:</u> for a polar curve r = f(&theta;),", eq('&rho; = ' + fr('(r&sup2; + r<sub>1</sub>&sup2;)<sup>3/2</sup>', 'r&sup2; + 2r<sub>1</sub>&sup2; &minus; r r<sub>2</sub>') + ', &nbsp; r<sub>1</sub> = ' + fr('dr', 'd&theta;') + ', &nbsp; r<sub>2</sub> = ' + fr('d&sup2;r', 'd&theta;&sup2;'))],
   'Welcome. Walk along the heart-shaped curve called the cardioid, r equals a times one minus cosine theta. At each point the road bends by a certain amount. The circle that hugs the curve there is the circle of curvature, and its radius is the radius of curvature, rho. Watch the point move: where the bend is tight the circle is small, where it is gentle the circle is large. For polar curves we use this formula, with r one and r two the first and second derivatives of r with respect to theta.'),
  ('Differentiate r', ["<u>Solution:</u> r = a(1 &minus; cos&theta;), so", eq('r<sub>1</sub> = a sin&theta;, &nbsp; r<sub>2</sub> = a cos&theta;', 1)],
   'Step one. Differentiate r. r one is a sine theta, and r two is a cosine theta.'),
  ('Top part of the formula', [eq('r&sup2; + r<sub>1</sub>&sup2; = a&sup2;(1 &minus; cos&theta;)&sup2; + a&sup2; sin&sup2;&theta; = a&sup2;(2 &minus; 2cos&theta;)'), eq('= 2a &middot; a(1 &minus; cos&theta;) = 2ar', 2)],
   'Step two. Find r squared plus r one squared. It is a squared times one minus cosine theta, squared, plus a squared sine squared theta. Expand: a squared times two minus two cosine theta, and that is two a times r, because r is a times one minus cosine theta.'),
  ('Bottom part of the formula', [eq('r&sup2; + 2r<sub>1</sub>&sup2; &minus; r r<sub>2</sub> = a&sup2;[(1 &minus; cos&theta;)&sup2; + 2sin&sup2;&theta; &minus; (1 &minus; cos&theta;)cos&theta;]'),
    eq('= a&sup2;[1 &minus; 2cos&theta; + cos&sup2;&theta; + 2 &minus; 2cos&sup2;&theta; &minus; cos&theta; + cos&sup2;&theta;]'), eq('= 3a&sup2;(1 &minus; cos&theta;) = 3ar', 3)],
   'Step three. The denominator: r squared plus two r one squared minus r times r two. Substitute and expand, and the cosine squared terms cancel. What is left is three a squared times one minus cosine theta, which is three a r.'),
  ('Put in the formula', ["From (2) and (3),", eq('&rho; = ' + fr('(2ar)<sup>3/2</sup>', '3ar') + ' = ' + fr('(2ar)&radic;(2ar)', '3ar')), box('&rho; = <b>' + fr('2', '3') + '&radic;(2ar)</b> &nbsp; Proved.')],
   'Step four. Put both into the formula. Two a r to the power three halves, divided by three a r. Cancel a r, and we are left with two thirds root two a r. In the picture, the number from the formula matches the radius of the circle. Proved.')])

# ---------------------------------------------------------------- Q4(c)
q2('4(c)', 'o24-asymptotes-cubic', 6, 'Asymptotes', 'Asymptotes of x&sup3; + x&sup2;y &minus; xy&sup2; &minus; y&sup3; &minus; 3x &minus; y &minus; 1 = 0',
 'the long-distance direction of a curve: far from home, the curve settles along straight guide lines that it follows closer and closer but never touches.',
 'win(-4.6,4.6,-3.5,3.5);frame();clipOn();\n'
 'if(!window._m4){const nx=230,ny=175,F=(x,y)=>x*x*x+x*x*y-x*y*y-y*y*y-3*x-y-1,sg=[],X=i=>-4.6+9.2*i/nx,Y=j=>-3.5+7*j/ny;\n'
 'for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){const v=[F(X(i),Y(j)),F(X(i+1),Y(j)),F(X(i+1),Y(j+1)),F(X(i),Y(j+1))],px=[[X(i),Y(j)],[X(i+1),Y(j)],[X(i+1),Y(j+1)],[X(i),Y(j+1)]],pts=[];\n'
 'for(let e=0;e<4;e++){const a=v[e],b=v[(e+1)%4];if((a<0)!=(b<0)){const t=a/(a-b),p=px[e],q=px[(e+1)%4];pts.push([p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1])])}}\n'
 'if(pts.length==2)sg.push(pts);else if(pts.length==4){sg.push([pts[0],pts[1]]);sg.push([pts[2],pts[3]])}}window._m4=sg}\n'
 'ln2(-4.6,-4.6,4.6,4.6,red,2,true);ln2(-4.6,5.6,4.6,-3.6,good,2,true);ln2(-4.6,3.6,4.6,-5.6,good,2,true);\n'
 'c.strokeStyle=wire;c.lineWidth=3.5;c.setLineDash([]);c.beginPath();window._m4.forEach(s=>{c.moveTo(GX(s[0][0]),GY(s[0][1]));c.lineTo(GX(s[1][0]),GY(s[1][1]))});c.stroke();c.restore();\n'
 'tx("curve: x\\u00b3 + x\\u00b2y \\u2212 xy\\u00b2 \\u2212 y\\u00b3 \\u2212 3x \\u2212 y \\u2212 1 = 0",14,28,wire,12);tx("dashed: y = x (red),  x + y = 1 and x + y = \\u22121 (green)",14,48,mute,12);\n',
 'The copper curve runs along the three dashed guide lines when it goes far away.', 'A cubic curve with three straight asymptotes',
 [('Split by degree', ["<u>Given:</u> x&sup3; + x&sup2;y &minus; xy&sup2; &minus; y&sup3; &minus; 3x &minus; y &minus; 1 = 0.", "<u>To find:</u> all asymptotes.",
    "Writing the equation as &phi;<sub>3</sub> + &phi;<sub>2</sub> + &phi;<sub>1</sub> + &phi;<sub>0</sub> = 0,",
    eq('&phi;<sub>3</sub> = x&sup3; + x&sup2;y &minus; xy&sup2; &minus; y&sup3;, &nbsp; &phi;<sub>2</sub> = 0, &nbsp; &phi;<sub>1</sub> = &minus;3x &minus; y, &nbsp; &phi;<sub>0</sub> = &minus;1')],
   'Welcome. An asymptote is a straight guide line that a curve follows when it runs far away, getting closer and closer without touching. Here is the curve. We split the equation by degree. The cubic terms are phi three. There are no square terms, so phi two is zero. Phi one is minus three x minus y, and phi zero is minus one.'),
  ('The slopes m', ["<u>Solution:</u> Put x = 1, y = m in &phi;<sub>3</sub>:", eq('&phi;<sub>3</sub>(m) = 1 + m &minus; m&sup2; &minus; m&sup3; = (1 + m)(1 &minus; m&sup2;) = (1 + m)&sup2;(1 &minus; m)', 1),
    "&phi;<sub>3</sub>(m) = 0 gives m = 1 (once) and m = &minus;1 (twice).", "The coefficients of x&sup3; and y&sup3; are not zero, so no asymptote is parallel to an axis."],
   'Step one. Put x equal to one and y equal to m in phi three. We get one plus m minus m squared minus m cubed, which factorises as one plus m, squared, times one minus m. So m equals one once, and m equals minus one twice. These are the slopes of the asymptotes. Since x cubed and y cubed both appear, there is no asymptote parallel to an axis.'),
  ('The simple root m = 1', ["For a simple root, &nbsp; c = &minus;" + fr('&phi;<sub>2</sub>(m)', '&phi;<sub>3</sub>&prime;(m)') + ".", "&phi;<sub>3</sub>&prime;(m) = 1 &minus; 2m &minus; 3m&sup2; = &minus;4 at m = 1, and &phi;<sub>2</sub>(m) = 0, so c = 0.",
    "<b>Asymptote: y = x.</b>"],
   'Step two. For the simple root m equals one, the intercept is c equals minus phi two over phi three dash. Phi two is zero, so c is zero. The asymptote is y equals x.'),
  ('The repeated root m = -1', ["For a double root, c is given by", eq(fr('c&sup2;', '2!') + ' &phi;<sub>3</sub>&Prime;(m) + c &phi;<sub>2</sub>&prime;(m) + &phi;<sub>1</sub>(m) = 0', 2),
    "At m = &minus;1: &phi;<sub>3</sub>&Prime; = &minus;2 &minus; 6m = 4, &nbsp; &phi;<sub>2</sub>&prime; = 0, &nbsp; &phi;<sub>1</sub> = &minus;3 &minus; m = &minus;2.", "So 2c&sup2; &minus; 2 = 0, &nbsp; c = &plusmn;1.",
    "<b>Asymptotes: y = &minus;x + 1 and y = &minus;x &minus; 1.</b>"],
   'Step three. The root m equals minus one is repeated, so we use the second-order equation: c squared over two factorial times phi three double dash, plus c times phi two dash, plus phi one, equals zero. Phi three double dash at minus one is four, phi two dash is zero, and phi one at minus one is minus two. So two c squared minus two is zero, and c equals plus or minus one. Two parallel asymptotes: y equals minus x plus one, and y equals minus x minus one.'),
  ('Answer', [box('The asymptotes are <b>y = x</b>, &nbsp; <b>x + y &minus; 1 = 0</b> &nbsp; and &nbsp; <b>x + y + 1 = 0</b>.')],
   'Step four. Collect the answer. The curve has three asymptotes: y equals x, x plus y equals one, and x plus y equals minus one. The picture shows the curve hugging all three.')])


for k in L:
    build(k)
print(len(L), 'lessons built')
sys.path.insert(0, here)
from add_ui import patch  # shared lesson UI (add_ui.py itself is not run and not changed)
from o24_pointers import PTR_O24  # teacher's pointer targets for every o24 lesson
for k in L:
    patch(k['folder'], PTR_O24[k['folder']])
