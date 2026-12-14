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

def q2(no, folder, marks, topic, title, real, draw, hint, aria, steps, tag=None):
    """Like q(), but with your own canvas drawing code (draw = JS string) instead of a single plotted function."""
    sol = [["<div class='ttl'>Ans. to the Q. No. %s</div>" % no] + steps[0][1]] + [s[1] for s in steps[1:]]
    data = 'const SOL=%s;\nconst N=%s;\nconst T=%s;' % (json.dumps(sol), json.dumps([s[2] for s in steps]), json.dumps([s[0] for s in steps]))
    lesson(folder=folder, tag=tag or 'AMIE Oct 2024 Q' + no, marks=marks, topic=topic, title=title, meta=title + '. AMIE Mathematics-I October 2024.',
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
   'Step five. So the condition is one over a minus one over b equals one over a one minus one over b one. In our picture the ellipse gives twenty five minus nine, sixteen. The hyperbola gives ten plus six, also sixteen. They share the same foci, and the tangents meet at ninety degrees.')], tag='AMIE Oct 2024 Q4(a) &amp; Apr 2024 Q4(a)')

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


# ================================================================ batch 2: Oct 2024 Q5(a), Q5(c), Q6(a), Q6(b), Q6(c)
def det(a, b): return '<span class="det"><b>i</b><b>j</b><b>k</b>%s%s</span>' % (''.join('<span>%s</span>' % v for v in a), ''.join('<span>%s</span>' % v for v in b))

# ---------------------------------------------------------------- Q5(a)
q2('5(a)', 'o24-altitudes-concurrent', 7, 'Vectors', 'Perpendiculars from the vertices of a triangle meet at one point (vector method)',
 'three roads, each running from a corner of a triangular plot straight across to meet the opposite side at 90&deg;: they all cross at one point, the orthocentre. Move the corner A (it slides by itself) and the three lines still meet.',
 'const t=performance.now()/2000,A=[1.8*Math.sin(t),4],B=[-3,0],C=[4,0];win(-5.5,5.5,-2,6.37);frame();clipOn();\n'
 'const dd=(u,v)=>u[0]*v[0]+u[1]*v[1],sb=(u,v)=>[u[0]-v[0],u[1]-v[1]],CB=sb(C,B),CA=sb(C,A),d1=dd(CB,A),d2=dd(CA,B),dt=CB[0]*CA[1]-CB[1]*CA[0],H=[(d1*CA[1]-CB[1]*d2)/dt,(CB[0]*d2-CA[0]*d1)/dt];\n'
 'const ft=(V,P,Q)=>{const d=sb(Q,P),k=dd(sb(V,P),d)/dd(d,d);return[P[0]+k*d[0],P[1]+k*d[1]]};\n'
 '[[A,B],[B,C],[C,A]].forEach(e=>ln2(e[0][0],e[0][1],e[1][0],e[1][1],ink,3,false));const fa=ft(A,B,C),fb=ft(B,C,A),fc=ft(C,A,B);\n'
 'if(st>=1){ln2(A[0],A[1],fa[0],fa[1],wire,2.5,true);ln2(B[0],B[1],fb[0],fb[1],good,2.5,true);pt(H[0],H[1],ink,false,"O")}\n'
 'if(st>=4)ln2(C[0],C[1],fc[0],fc[1],red,2.5,true);c.restore();tx("A",GX(A[0])+8,GY(A[1])-8,ink,15);tx("B",GX(B[0])-18,GY(B[1])+16,ink,15);tx("C",GX(C[0])+8,GY(C[1])+16,ink,15);\n'
 'tx("perpendicular from A (blue), from B (green), from C (red)",14,28,mute,12);\n',
 'Corner A moves. The perpendiculars from A and B meet at O; the one from C always passes through the same point.', 'A triangle with its three perpendiculars meeting at one point',
 [('The aim', ["<u>To prove:</u> the perpendiculars drawn from the vertices of a triangle to the opposite sides are concurrent.", "<u>Method:</u> let the perpendiculars from A and B meet at O. Take O as the origin and let <b>OA = a</b>, <b>OB = b</b>, <b>OC = c</b>."],
   'Welcome. Take any triangle and draw a perpendicular from each corner to the opposite side. Do the three lines meet at one point? Watch the picture: corner A moves, and still all three lines meet. We will prove it with vectors. The idea is clever and short: let two of the lines meet at a point O, make O the origin, and show that the third line must also pass through O.'),
  ('Two lines meet at O', ["<u>Proof:</u> The perpendiculars from A to BC and from B to CA are not parallel, because BC and CA are not parallel. So they meet at a point O.", "Take O as the origin. Then OA = <b>a</b>, OB = <b>b</b>, OC = <b>c</b>, and BC = <b>c</b> &minus; <b>b</b>, CA = <b>a</b> &minus; <b>c</b>, AB = <b>b</b> &minus; <b>a</b>."],
   'Step one. The perpendiculars from A and from B are not parallel, so they must cross. Call the crossing O and take it as the origin. Then the vectors O A, O B, O C are a, b and c. The sides are c minus b, a minus c, and b minus a.'),
  ('OA is perpendicular to BC', ["OA &perp; BC, so the dot product is zero:", eq('<b>a</b> &middot; (<b>c</b> &minus; <b>b</b>) = 0 &nbsp;' + IM + ' &nbsp; <b>a</b> &middot; <b>c</b> = <b>a</b> &middot; <b>b</b>', 1)],
   'Step two. O A is perpendicular to B C. Two perpendicular vectors have dot product zero. So a dot c minus b is zero, which means a dot c equals a dot b.'),
  ('OB is perpendicular to CA', ["OB &perp; CA, so", eq('<b>b</b> &middot; (<b>a</b> &minus; <b>c</b>) = 0 &nbsp;' + IM + ' &nbsp; <b>b</b> &middot; <b>a</b> = <b>b</b> &middot; <b>c</b>', 2)],
   'Step three. In the same way, O B is perpendicular to C A. So b dot a minus c is zero, which means b dot a equals b dot c.'),
  ('OC is perpendicular to AB', ["From (1) and (2): &nbsp; <b>a</b> &middot; <b>c</b> = <b>a</b> &middot; <b>b</b> = <b>b</b> &middot; <b>c</b>, &nbsp; so <b>a</b> &middot; <b>c</b> = <b>b</b> &middot; <b>c</b>.", eq('<b>c</b> &middot; (<b>a</b> &minus; <b>b</b>) = 0 &nbsp;' + IM + ' &nbsp; OC &perp; AB', 3),
    "So the perpendicular from C to AB also passes through O.", box('The three perpendiculars are concurrent at O (the orthocentre). &nbsp; <b>Proved.</b>')],
   'Step four. From the last two results, a dot c equals b dot c. Move everything to one side: c dot a minus b equals zero. That says O C is perpendicular to A B. So the perpendicular from C also goes through O. All three lines meet at O. Proved.')])

# ---------------------------------------------------------------- Q5(c)
q2('5(c)', 'o24-plane-unit-normal', 6, 'Vectors', 'A unit vector perpendicular to the plane of two vectors, and the angle between them',
 'a flat roof panel held up by two rafters a and b: the direction that sticks straight out of the panel is the normal, and the cross product gives it.',
 GRID3 + 'const a=[4,3,-1],b=[2,-6,-3],n=nrm(cr(a,b)).map(v=>-v);\n'
 'if(st>=1){const q=[O,a,ad(a,b),b].map(pr);c.beginPath();q.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath();c.globalAlpha=.16;c.fillStyle=wire;c.fill();c.globalAlpha=1;c.strokeStyle=wire;c.lineWidth=1.5;c.stroke()}\n'
 'arrow(O,a,wire,3.5,false,"a");arrow(O,b,good,3.5,false,"b");if(st>=2)arrow(O,sc(n,5),red,4,false,"n = (3i - 2j + 6k)/7");if(st>=3)seg(a,b,mute,1.5,true);\n'
 'c.font="13px ui-monospace,Menlo,monospace";c.fillStyle=ink;c.fillText("a = (4, 3, -1)   b = (2, -6, -3)",14,26);if(st>=3)c.fillText("angle between a and b = 101.3 deg",14,46);\n' + ROT,
 'Drag to turn the scene. The red arrow stands at 90&deg; to both a and b.', 'Two vectors, their plane and the normal arrow',
 [('The question', ["<u>Given:</u> <b>a</b> = 4<b>i</b> + 3<b>j</b> &minus; <b>k</b>, &nbsp; <b>b</b> = 2<b>i</b> &minus; 6<b>j</b> &minus; 3<b>k</b>.", "<u>To find:</u> (i) a unit vector perpendicular to the plane of <b>a</b> and <b>b</b>; (ii) the angle between them."],
   'Welcome. Two vectors a and b, drawn from the same point, lie in one flat plane. The cross product a cross b points straight out of that plane. Dividing by its length gives a unit vector. We also need the angle between a and b, which the dot product gives.'),
  ('The cross product', ["<u>Solution:</u> A vector perpendicular to the plane of <b>a</b> and <b>b</b> is <b>a</b> &times; <b>b</b>.", eq('<b>a</b> &times; <b>b</b> = ' + det(['4', '3', '&minus;1'], ['2', '&minus;6', '&minus;3'])),
    eq('= <b>i</b>(&minus;9 &minus; 6) &minus; <b>j</b>(&minus;12 + 2) + <b>k</b>(&minus;24 &minus; 6) = &minus;15<b>i</b> + 10<b>j</b> &minus; 30<b>k</b>', 1)],
   'Step one. Expand the determinant. The i part is minus nine minus six, which is minus fifteen. The j part is minus of minus twelve plus two, which is plus ten. The k part is minus twenty four minus six, which is minus thirty. So a cross b is minus fifteen i, plus ten j, minus thirty k.'),
  ('The unit vector', ["From (1), &nbsp; |<b>a</b> &times; <b>b</b>| = &radic;(225 + 100 + 900) = &radic;1225 = 35.", eq('<b>n</b> = &plusmn; ' + fr('<b>a</b> &times; <b>b</b>', '|<b>a</b> &times; <b>b</b>|') + ' = &plusmn; ' + fr('&minus;15<b>i</b> + 10<b>j</b> &minus; 30<b>k</b>', '35') + ' = &plusmn; ' + fr('3<b>i</b> &minus; 2<b>j</b> + 6<b>k</b>', '7'), 2)],
   'Step two. The length of a cross b is the square root of two twenty five plus one hundred plus nine hundred, which is thirty five. Divide by thirty five. We get plus or minus three i minus two j plus six k, all over seven. Both signs are correct, because the plane has two sides.'),
  ('The angle', ["<b>a</b> &middot; <b>b</b> = (4)(2) + (3)(&minus;6) + (&minus;1)(&minus;3) = 8 &minus; 18 + 3 = &minus;7", "|<b>a</b>| = &radic;(16 + 9 + 1) = &radic;26, &nbsp; |<b>b</b>| = &radic;(4 + 36 + 9) = 7",
    eq('cos&theta; = ' + fr('<b>a</b> &middot; <b>b</b>', '|<b>a</b>||<b>b</b>|') + ' = ' + fr('&minus;7', '7&radic;26') + ' = &minus;' + fr('1', '&radic;26')), eq('&theta; = cos<sup>&minus;1</sup>(&minus;1/&radic;26) &asymp; 101.3&deg;', 3)],
   'Step three. For the angle, use the dot product. a dot b is eight minus eighteen plus three, which is minus seven. The lengths are root twenty six and seven. So cosine theta is minus one over root twenty six, and theta is about one hundred and one point three degrees.'),
  ('Answer', [box('(i) Unit vector &perp; plane: &nbsp; <b>&plusmn;(3<b>i</b> &minus; 2<b>j</b> + 6<b>k</b>)/7</b><br>(ii) Angle between <b>a</b> and <b>b</b>: &nbsp; <b>cos<sup>&minus;1</sup>(&minus;1/&radic;26) &asymp; 101.3&deg;</b>'),
    "Check: |<b>a</b> &times; <b>b</b>| = |<b>a</b>||<b>b</b>| sin&theta; = &radic;26 &middot; 7 &middot; (5/&radic;26) = 35. &nbsp; &#10003;"],
   'Step four. The answer: the unit vector is plus or minus three i minus two j plus six k over seven, and the angle is about one hundred and one point three degrees. As a check, length of a cross b equals the product of the lengths times sine theta, and that gives thirty five again.')])

# ---------------------------------------------------------------- Q6(a)
q2('6(a)', 'o24-tetrahedron-volume', 7, 'Vectors', 'Volume of the tetrahedron with vertices A(2, &minus;1, &minus;3), B(4, 1, 3), C(3, 2, &minus;1), D(1, 4, 2)',
 'a pyramid-shaped heap of soil with a triangular base: its volume is one sixth of the box (parallelepiped) built on the three edges from one corner.',
 GRID3 + 'const A=[2,-1,-3],B=[4,1,3],C=[3,2,-1],D=[1,4,2];\n'
 'if(st>=4)[[A,B,C],[A,B,D],[A,C,D],[B,C,D]].forEach(f=>{const q=f.map(pr);c.beginPath();q.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath();c.globalAlpha=.1;c.fillStyle=wire;c.fill();c.globalAlpha=1});\n'
 '[[A,B],[A,C],[A,D],[B,C],[B,D],[C,D]].forEach(e=>seg(e[0],e[1],mute,2,false));\n'
 'if(st>=1){arrow(A,B,wire,3,false,"AB");arrow(A,C,good,3,false,"AC");arrow(A,D,red,3,false,"AD")}\n'
 'dot(A,ink,"A");dot(B,ink,"B");dot(C,ink,"C");dot(D,ink,"D");\n'
 'c.font="13px ui-monospace,Menlo,monospace";c.fillStyle=ink;if(st>=3)c.fillText("triple product = 44",14,26);if(st>=4)c.fillText("V = 44/6 = 22/3 cubic units",14,46);\n' + ROT,
 'Drag to turn the tetrahedron. The three arrows from A are the edges used in the formula.', 'A tetrahedron with three edges from vertex A',
 [('Formula', ["<u>Given:</u> A(2, &minus;1, &minus;3), B(4, 1, 3), C(3, 2, &minus;1), D(1, 4, 2).", "<u>To find:</u> the volume of the tetrahedron ABCD.", "<u>Formula:</u> &nbsp;V = <sup>1</sup>/<sub>6</sub> | <b>AB</b> &middot; (<b>AC</b> &times; <b>AD</b>) |"],
   'Welcome. A tetrahedron is a pyramid with a triangular base. Take the three edges from corner A: A B, A C and A D. They build a box, called a parallelepiped, and its volume is the scalar triple product. The tetrahedron is exactly one sixth of that box. So V is one sixth of the triple product, in absolute value.'),
  ('The three edges', ["<u>Solution:</u>", eq('<b>AB</b> = (4 &minus; 2)<b>i</b> + (1 + 1)<b>j</b> + (3 + 3)<b>k</b> = 2<b>i</b> + 2<b>j</b> + 6<b>k</b>', 1), eq('<b>AC</b> = <b>i</b> + 3<b>j</b> + 2<b>k</b>', 2), eq('<b>AD</b> = &minus;<b>i</b> + 5<b>j</b> + 5<b>k</b>', 3)],
   'Step one. Subtract the coordinates of A from each other point. A B is two, two, six. A C is one, three, two. A D is minus one, five, five.'),
  ('Cross product AC &times; AD', [eq('<b>AC</b> &times; <b>AD</b> = ' + det(['1', '3', '2'], ['&minus;1', '5', '5'])), eq('= <b>i</b>(15 &minus; 10) &minus; <b>j</b>(5 + 2) + <b>k</b>(5 + 3) = 5<b>i</b> &minus; 7<b>j</b> + 8<b>k</b>', 4)],
   'Step two. First the cross product of A C and A D. The i part is fifteen minus ten, which is five. The j part is minus of five plus two, which is minus seven. The k part is five plus three, which is eight.'),
  ('Dot with AB', ["From (1) and (4),", eq('<b>AB</b> &middot; (<b>AC</b> &times; <b>AD</b>) = (2)(5) + (2)(&minus;7) + (6)(8) = 10 &minus; 14 + 48 = 44', 5)],
   'Step three. Now dot A B with this result. Two times five, plus two times minus seven, plus six times eight. That is ten minus fourteen plus forty eight, which is forty four.'),
  ('Answer', ["From (5),", eq('V = ' + fr('1', '6') + ' |44| = ' + fr('22', '3')), box('Volume of the tetrahedron = <b>22/3 &asymp; 7.33</b> cubic units.')],
   'Step four. The volume is one sixth of forty four, which is twenty two thirds, about seven point three three cubic units.')])

# ---------------------------------------------------------------- Q6(b)
q2('6(b)', 'o24-moment-three-forces', 7, 'Vectors', 'Moment of three forces acting at A(0, 1, 2) about the point B(1, &minus;2, 0)',
 'three ropes pulling on the same bolt at A: how hard do they twist a beam about the support point B? The twist (moment) is r &times; F.',
 GRID3 + 'const B=[1,-2,0],A=[0,1,2],F1=[1,2,-3],F2=[2,3,4],F3=[-1,-1,1],F=ad(ad(F1,F2),F3),r=ad(A,sc(B,-1)),M=cr(r,F);\n'
 'dot(B,ink,"B");dot(A,ink,"A");arrow(A,ad(A,F1),wire,2.5,false,"F1");arrow(A,ad(A,F2),good,2.5,false,"F2");arrow(A,ad(A,F3),mute,2.5,false,"F3");\n'
 'if(st>=1)arrow(A,ad(A,F),red,4.5,false,"F = F1+F2+F3");if(st>=2)arrow(B,A,ink,2.5,true,"r = BA");if(st>=3)arrow(B,ad(B,sc(M,.5)),red,4,false,"M = r x F");\n'
 'c.font="13px ui-monospace,Menlo,monospace";c.fillStyle=ink;if(st>=1)c.fillText("F = (2, 4, 2)",14,26);if(st>=3)c.fillText("M = (-2, 6, -10)  (drawn half size)",14,46);\n' + ROT,
 'Drag to turn the scene. The moment arrow (red, from B) stands at 90&deg; to both r and F.', 'Three forces at A and their moment about B',
 [('The question', ["<u>Given:</u> forces <b>F</b><sub>1</sub> = <b>i</b> + 2<b>j</b> &minus; 3<b>k</b>, &nbsp; <b>F</b><sub>2</sub> = 2<b>i</b> + 3<b>j</b> + 4<b>k</b>, &nbsp; <b>F</b><sub>3</sub> = &minus;<b>i</b> &minus; <b>j</b> + <b>k</b>, all acting at A(0, 1, 2).", "<u>To find:</u> the vector moment of the forces about B(1, &minus;2, 0)."],
   'Welcome. Three forces pull at the same point A. We want their total twisting effect about the point B. That twisting effect is called the moment, and it is r cross F, where r goes from B to A. Because all three forces act at the same point, we can add the forces first and take one cross product.'),
  ('Resultant force', ["<u>Solution:</u> All forces act at A, so their moment is the moment of their resultant.", eq('<b>F</b> = <b>F</b><sub>1</sub> + <b>F</b><sub>2</sub> + <b>F</b><sub>3</sub> = (1 + 2 &minus; 1)<b>i</b> + (2 + 3 &minus; 1)<b>j</b> + (&minus;3 + 4 + 1)<b>k</b> = 2<b>i</b> + 4<b>j</b> + 2<b>k</b>', 1)],
   'Step one. Add the three forces. The i parts give one plus two minus one, which is two. The j parts give two plus three minus one, which is four. The k parts give minus three plus four plus one, which is two.'),
  ('Position vector r', ["The vector from B to the point of action A:", eq('<b>r</b> = <b>BA</b> = (0 &minus; 1)<b>i</b> + (1 + 2)<b>j</b> + (2 &minus; 0)<b>k</b> = &minus;<b>i</b> + 3<b>j</b> + 2<b>k</b>', 2)],
   'Step two. The arm r goes from B to A. Subtract the coordinates of B from A. We get minus one, three, two.'),
  ('Moment M = r &times; F', [eq('<b>M</b> = <b>r</b> &times; <b>F</b> = ' + det(['&minus;1', '3', '2'], ['2', '4', '2'])), eq('= <b>i</b>(6 &minus; 8) &minus; <b>j</b>(&minus;2 &minus; 4) + <b>k</b>(&minus;4 &minus; 6) = &minus;2<b>i</b> + 6<b>j</b> &minus; 10<b>k</b>', 3)],
   'Step three. Now r cross F. The i part is six minus eight, minus two. The j part is minus of minus two minus four, which is plus six. The k part is minus four minus six, which is minus ten. The moment is minus two i, plus six j, minus ten k.'),
  ('Answer', ["Magnitude: &nbsp; |<b>M</b>| = &radic;(4 + 36 + 100) = &radic;140 = 2&radic;35 &asymp; 11.83.", box('Vector moment about B = <b>&minus;2<b>i</b> + 6<b>j</b> &minus; 10<b>k</b></b>, &nbsp; magnitude 2&radic;35 &asymp; 11.83 units.')],
   'Step four. The vector moment about B is minus two i plus six j minus ten k. Its size is the square root of one hundred and forty, about eleven point eight three. The arrow stands at ninety degrees to both r and F, as the picture shows.')])

# ---------------------------------------------------------------- Q6(c)
q2('6(c)', 'o24-work-force-path', 6, 'Vectors', 'Work done by F = 4i &minus; 3j + 2k moving an object from (3, 2, &minus;1) to (2, &minus;1, 4)',
 'pushing a trolley along a straight track: only the part of the push that points along the track does work. Work = F &middot; d.',
 GRID3 + 'const P=[3,2,-1],Q=[2,-1,4],d=[-1,-3,5],F=[4,-3,2],k=15/35;\n'
 'dot(P,ink,"P");dot(Q,ink,"Q");if(st>=1)arrow(P,Q,wire,3.5,false,"d = PQ");arrow(P,ad(P,F),red,3.5,false,"F");\n'
 'if(st>=2){arrow(P,ad(P,sc(d,k)),good,5,false,"part of F along d");seg(ad(P,F),ad(P,sc(d,k)),mute,1.5,true)}\n'
 'c.font="13px ui-monospace,Menlo,monospace";c.fillStyle=ink;if(st>=2)c.fillText("W = F . d = 15",14,26);\n' + ROT,
 'Drag to turn the scene. The green arrow is the part of the force that points along the path; only it does work.', 'A force and a straight path from P to Q',
 [('The question', ["<u>Given:</u> force <b>F</b> = 4<b>i</b> &minus; 3<b>j</b> + 2<b>k</b>; the object moves along a straight line from P(3, 2, &minus;1) to Q(2, &minus;1, 4).", "<u>To find:</u> the work done.", "<u>Formula:</u> work done W = <b>F</b> &middot; <b>d</b>, where <b>d</b> is the displacement."],
   'Welcome. Imagine pushing a trolley along a straight track. Only the part of your push that points along the track moves it forward, and that part does the work. The formula is simple: work equals the dot product of force and displacement.'),
  ('Displacement', ["<u>Solution:</u>", eq('<b>d</b> = <b>PQ</b> = (2 &minus; 3)<b>i</b> + (&minus;1 &minus; 2)<b>j</b> + (4 + 1)<b>k</b> = &minus;<b>i</b> &minus; 3<b>j</b> + 5<b>k</b>', 1)],
   'Step one. The displacement d goes from P to Q. Subtract the coordinates of P from Q. We get minus one, minus three, five.'),
  ('Work = F &middot; d', ["From (1),", eq('W = <b>F</b> &middot; <b>d</b> = (4)(&minus;1) + (&minus;3)(&minus;3) + (2)(5) = &minus;4 + 9 + 10 = 15', 2)],
   'Step two. Multiply matching parts and add. Four times minus one is minus four. Minus three times minus three is nine. Two times five is ten. The total is fifteen.'),
  ('Answer', [box('Work done = <b>15</b> units of work.'), "(In SI units, 15 J if F is in newtons and the distance in metres.)"],
   'Step three. The work done is fifteen units. If the force is in newtons and the distance in metres, that is fifteen joules. In the picture, the green arrow is the useful part of the force along the path.')])


# ================================================================ batch 3: Oct 2024 Q7(a), Q7(b), Q7(c)
PATCH = 'function patchc(ctr,nv,half,col,al){const n0=nrm(nv),hp=Math.abs(n0[0])<.9?[1,0,0]:[0,1,0],u=nrm(cr(n0,hp)),v=nrm(cr(n0,u));const cs=[[1,1],[1,-1],[-1,-1],[-1,1]].map(([x,y])=>pr(ad(ctr,ad(sc(u,x*half),sc(v,y*half)))));c.beginPath();cs.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.closePath();c.globalAlpha=al;c.fillStyle=col;c.fill();c.globalAlpha=1;c.strokeStyle=col;c.lineWidth=1.5;c.stroke()}\n'

# ---------------------------------------------------------------- Q7(a)
q2('7(a)', 'o24-direction-cosines-right-angle', 7, '3D geometry', 'Lines with 2l + 2m &minus; n = 0 and mn + nl + lm = 0 are at right angles',
 'two straight pipes whose directions are tied together by two rules; solving the rules gives two definite directions, and they turn out to be exactly 90&deg; apart.',
 GRID3 + 'const d1=[1,-2,-2],d2=[2,-1,2];\n'
 'if(st>=3)arrow(O,sc(d1,1.6),wire,4,false,"1 : -2 : -2");if(st>=3)arrow(O,sc(d2,1.6),good,4,false,"2 : -1 : 2");\n'
 'if(st>=4){const p=pr(sc(nrm(d1),1.2)),q=pr(ad(sc(nrm(d1),1.2),sc(nrm(d2),1.2))),r=pr(sc(nrm(d2),1.2));c.strokeStyle=red;c.lineWidth=2;c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(q[0],q[1]);c.lineTo(r[0],r[1]);c.stroke()}\n'
 'dot(O,ink,"O");c.font="13px ui-monospace,Menlo,monospace";c.fillStyle=ink;if(st>=2)c.fillText("(2l + m)(l + 2m) = 0",14,26);if(st>=4)c.fillText("1(2) + (-2)(-1) + (-2)(2) = 0: right angle",14,46);\n' + ROT,
 'Drag to turn the scene. Two lines through O, and the red corner shows the right angle between them.', 'Two lines through the origin at a right angle',
 [('The question', ["<u>Given:</u> the direction cosines <i>l, m, n</i> of the lines satisfy", eq('2l + 2m &minus; n = 0', 1), eq('mn + nl + lm = 0', 2), "<u>To show:</u> the lines are at right angles."],
   'Welcome. A line in space has direction cosines l, m, n. Here two rules tie them together. The first is a straight relation, two l plus two m minus n equals zero. The second is mn plus nl plus lm equals zero. Together the rules allow exactly two directions. We must show that these two lines are at right angles.'),
  ('Eliminate n', ["<u>Solution:</u> From (1), &nbsp; n = 2l + 2m. &nbsp; Put in (2):", eq('n(l + m) + lm = 0 &nbsp;' + IM + ' &nbsp; 2(l + m)&sup2; + lm = 0'), eq('2l&sup2; + 5lm + 2m&sup2; = 0', 3)],
   'Step one. From the first rule, n is two l plus two m. Put this into the second rule. We get n times l plus m, plus l m, which is two times l plus m squared, plus l m. Expand: two l squared, plus five l m, plus two m squared, equals zero.'),
  ('Factorise', ["From (3),", eq('(2l + m)(l + 2m) = 0', 4), "So &nbsp; m = &minus;2l &nbsp; or &nbsp; l = &minus;2m."],
   'Step two. This quadratic factorises neatly: two l plus m, times l plus two m, equals zero. So either m is minus two l, or l is minus two m. These are the two lines.'),
  ('The two directions', ["<u>Case 1:</u> m = &minus;2l, &nbsp; n = 2l + 2m = &minus;2l. &nbsp; So &nbsp; l : m : n = 1 : &minus;2 : &minus;2.", "<u>Case 2:</u> l = &minus;2m, &nbsp; n = 2l + 2m = &minus;2m. &nbsp; So &nbsp; l : m : n = &minus;2 : 1 : &minus;2 = 2 : &minus;1 : 2.",
    "Direction cosines: &nbsp; &plusmn;(1, &minus;2, &minus;2)/3 &nbsp; and &nbsp; &plusmn;(2, &minus;1, 2)/3."],
   'Step three. In the first case m is minus two l and n is minus two l, so the ratios are one, minus two, minus two. In the second case l is minus two m and n is minus two m, so the ratios are minus two, one, minus two, which is the same as two, minus one, two. Both sets have length three, so the direction cosines are these numbers divided by three.'),
  ('Right angle', ["For the two lines, &nbsp; cos&theta; = l<sub>1</sub>l<sub>2</sub> + m<sub>1</sub>m<sub>2</sub> + n<sub>1</sub>n<sub>2</sub> = " + fr('(1)(2) + (&minus;2)(&minus;1) + (&minus;2)(2)', '9') + " = " + fr('2 + 2 &minus; 4', '9') + " = 0.",
    box('cos&theta; = 0, so &theta; = 90&deg;. The lines are at right angles. &nbsp; <b>Shown.</b>')],
   'Step four. The cosine of the angle is l one l two plus m one m two plus n one n two. That is two plus two minus four, over nine, which is zero. Cosine theta is zero, so theta is ninety degrees. The lines are at right angles. Shown.')])

# ---------------------------------------------------------------- Q7(b)
q2('7(b)', 'o24-line-parallel-to-planes-intersection', 7, '3D geometry', 'Line through (1, 2, 4) parallel to the line of the planes 3x + 2y &minus; z &minus; 4 = 0 and x &minus; 2y &minus; 2z = 5',
 'two roof slopes meet along a ridge; a new beam is to run parallel to that ridge through a given point. The ridge direction is at 90&deg; to both slope normals.',
 GRID3 + PATCH + 'const n1=[3,2,-1],n2=[1,-2,-2],d=cr(n1,n2),P=[1,2,4],k=.3;\n'
 'if(st>=1){arrow(O,sc(n1,.9),wire,3.5,false,"n1");arrow(O,sc(n2,.9),good,3.5,false,"n2")}\n'
 'if(st>=2)arrow(O,sc(d,.35),red,4,false,"d = n1 x n2");\n'
 'if(st>=3){seg(ad(P,sc(d,-k)),ad(P,sc(d,k)),red,3,false);dot(P,ink,"(1, 2, 4)");seg(O,P,mute,1.2,true)}\n'
 'c.font="13px ui-monospace,Menlo,monospace";c.fillStyle=ink;if(st>=2)c.fillText("d = (-6, 5, -8)",14,26);\n' + ROT,
 'Drag to turn the scene. The red arrow is at 90&deg; to both plane normals, so it points along the ridge.', 'Two plane normals, their cross product and the required line',
 [('The question', ["<u>Given:</u> the planes", eq('3x + 2y &minus; z &minus; 4 = 0', 1), eq('x &minus; 2y &minus; 2z = 5', 2), "<u>To find:</u> the equation of the line through (1, 2, 4) parallel to the line in which these planes meet."],
   'Welcome. Two planes meet along a straight line, like two roof slopes meeting at a ridge. We want a new line through the point one, two, four that runs parallel to that ridge. All we need is the direction of the ridge.'),
  ('Normals of the planes', ["<u>Solution:</u> The normals of (1) and (2) are", eq('<b>n</b><sub>1</sub> = 3<b>i</b> + 2<b>j</b> &minus; <b>k</b>, &nbsp; <b>n</b><sub>2</sub> = <b>i</b> &minus; 2<b>j</b> &minus; 2<b>k</b>'),
    "The line of intersection lies in both planes, so it is perpendicular to both normals."],
   'Step one. Read the normals from the coefficients: the first plane has normal three, two, minus one. The second has normal one, minus two, minus two. The ridge lies in both planes, so it is at right angles to both normals.'),
  ('Direction by cross product', ["A vector perpendicular to both is <b>d</b> = <b>n</b><sub>1</sub> &times; <b>n</b><sub>2</sub>:", eq('<b>d</b> = ' + det(['3', '2', '&minus;1'], ['1', '&minus;2', '&minus;2'])),
    eq('= <b>i</b>(&minus;4 &minus; 2) &minus; <b>j</b>(&minus;6 + 1) + <b>k</b>(&minus;6 &minus; 2) = &minus;6<b>i</b> + 5<b>j</b> &minus; 8<b>k</b>', 3)],
   'Step two. A vector at right angles to both normals is their cross product. The i part is minus four minus two, minus six. The j part is minus of minus six plus one, which is plus five. The k part is minus six minus two, minus eight. The ridge direction is minus six, five, minus eight.'),
  ('The line', ["The required line passes through (1, 2, 4) with direction ratios &minus;6, 5, &minus;8 (from (3)):", box('<b>' + fr('x &minus; 1', '&minus;6') + ' = ' + fr('y &minus; 2', '5') + ' = ' + fr('z &minus; 4', '&minus;8') + '</b> &nbsp; or &nbsp; ' + fr('x &minus; 1', '6') + ' = ' + fr('y &minus; 2', '&minus;5') + ' = ' + fr('z &minus; 4', '8')),
    "Check: &nbsp; <b>d</b> &middot; <b>n</b><sub>1</sub> = &minus;18 + 10 + 8 = 0, &nbsp; <b>d</b> &middot; <b>n</b><sub>2</sub> = &minus;6 &minus; 10 + 16 = 0. &nbsp; &#10003;"],
   'Step three. A line through a point with given direction ratios is x minus one over minus six, equals y minus two over five, equals z minus four over minus eight. Check: the direction dotted with each normal gives zero, so it really is parallel to the ridge.')])

# ---------------------------------------------------------------- Q7(c)
q2('7(c)', 'o24-plane-through-line-parallel-line', 6, '3D geometry', 'Plane through a given line and parallel to another line',
 'a flat board that must rest along one rod and stay parallel to a second rod: its tilt is fixed by the two rod directions, and its position by a point on the first rod.',
 GRID3 + PATCH + 'const P1=[1,-3,-1],d1=[3,4,2],d2=[2,-3,5],N=[26,-11,-17];\n'
 'if(st>=3)patchc(P1,N,3.2,wire,.18);\n'
 'seg(ad(P1,sc(d1,-1.2)),ad(P1,sc(d1,1.2)),good,3.5,false);dot(P1,ink,"P");arrow(ad(P1,sc(d1,1.2)),ad(ad(P1,sc(d1,1.2)),sc(d2,.8)),mute,2,true);\n'
 'arrow(O,sc(d2,.8),red,3.5,false,"d2");if(st>=2)arrow(P1,ad(P1,sc(N,.1)),ink,4,false,"N");\n'
 'c.font="13px ui-monospace,Menlo,monospace";c.fillStyle=ink;c.fillText("green: given line through P(1,-6,-1), d1 = 3,4,2 (view moved)",14,26);if(st>=2)c.fillText("N = (26, -11, -17)",14,46);\n' + ROT,
 'Drag to turn the scene. The green line lies in the plane; the second direction d2 is parallel to it; N stands at 90&deg; to both.', 'A plane containing one line and parallel to another',
 [('The question', ["<u>Given:</u> the line &nbsp;" + fr('x &minus; 1', '3') + " = " + fr('y + 6', '4') + " = " + fr('z + 1', '2') + " &nbsp; and the line &nbsp;" + fr('x &minus; 2', '2') + " = " + fr('y &minus; 1', '&minus;3') + " = " + fr('z &minus; 4', '5') + ".",
    "<u>To find:</u> the plane through the first line and parallel to the second."],
   'Welcome. We need a flat plane that contains the first line and is parallel to the second line. The first line pins the plane down at a point and gives one direction in it. The second line gives a second direction. Two directions fix the tilt of a plane.'),
  ('Point and directions', ["<u>Solution:</u> The first line passes through P(1, &minus;6, &minus;1) with direction <b>d</b><sub>1</sub> = 3<b>i</b> + 4<b>j</b> + 2<b>k</b>. The second line has direction <b>d</b><sub>2</sub> = 2<b>i</b> &minus; 3<b>j</b> + 5<b>k</b>.",
    "The plane contains <b>d</b><sub>1</sub> and is parallel to <b>d</b><sub>2</sub>, so its normal is perpendicular to both."],
   'Step one. The first line goes through the point one, minus six, minus one, with direction three, four, two. The second line has direction two, minus three, five. The plane contains the first direction and is parallel to the second, so the normal of the plane is at right angles to both directions.'),
  ('The normal N', ["<b>N</b> = <b>d</b><sub>1</sub> &times; <b>d</b><sub>2</sub> = " + det(['3', '4', '2'], ['2', '&minus;3', '5']),
    eq('= <b>i</b>(20 + 6) &minus; <b>j</b>(15 &minus; 4) + <b>k</b>(&minus;9 &minus; 8) = 26<b>i</b> &minus; 11<b>j</b> &minus; 17<b>k</b>', 1)],
   'Step two. The normal is d one cross d two. The i part is twenty plus six, twenty six. The j part is minus of fifteen minus four, which is minus eleven. The k part is minus nine minus eight, minus seventeen.'),
  ('Equation of the plane', ["The plane through P(1, &minus;6, &minus;1) with normal (26, &minus;11, &minus;17):", eq('26(x &minus; 1) &minus; 11(y + 6) &minus; 17(z + 1) = 0'), eq('26x &minus; 11y &minus; 17z &minus; 109 = 0', 2)],
   'Step three. A plane through a point with normal a, b, c is a times x minus x one, plus b times y minus y one, plus c times z minus z one, equals zero. Put in the point and the normal and expand. We get twenty six x minus eleven y minus seventeen z minus one hundred and nine equals zero.'),
  ('Check and answer', ["Check: &nbsp; <b>N</b> &middot; <b>d</b><sub>1</sub> = 78 &minus; 44 &minus; 34 = 0, &nbsp; <b>N</b> &middot; <b>d</b><sub>2</sub> = 52 + 33 &minus; 85 = 0. &nbsp; &#10003;",
    box('The required plane is <b>26x &minus; 11y &minus; 17z &minus; 109 = 0</b>.')],
   'Step four. As a check, the normal dotted with each direction gives zero, so the plane contains the first direction and is parallel to the second. The required plane is twenty six x minus eleven y minus seventeen z minus one hundred and nine equals zero.')])


for k in L:
    build(k)
print(len(L), 'lessons built')
sys.path.insert(0, here)
from add_ui import patch  # shared lesson UI (add_ui.py itself is not run and not changed)
from o24_pointers import PTR_O24  # teacher's pointer targets for every o24 lesson
for k in L:
    patch(k['folder'], PTR_O24[k['folder']])
