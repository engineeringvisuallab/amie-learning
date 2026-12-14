#!/usr/bin/env python3
"""April 2024 Mathematics-I lessons (a24-*). Run from repo root, then tools/build_catalog.py.
Same method as tools/build_oct2024_lessons.py. Pointer targets: tools/a24_pointers.py. Do not run tools/add_ui.py directly."""
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'build_2026_lessons.py')).read()
ROOT = os.path.dirname(here)
exec(src[:src.index('# ---------------------------------------------------------------- Q1(a)')])
exec(src[src.index('def build(k):'):src.index('for k in L:\n    build(k)')])

def fr(a, b): return '<span class="fr"><span>%s</span><span>%s</span></span>' % (a, b)
def eq(t, n=None): return '<div class="eq">%s%s</div>' % (t, '<span class="no">(%s)</span>' % n if n else '')
def pd(a, b): return fr('&part;' + a, '&part;' + b)
def box(t): return '<div class="box">%s</div>' % t
TH, IM = '&there4;', '&rArr;'

def q2(no, folder, marks, topic, title, real, draw, hint, aria, steps, tag=None):
    """draw = JS canvas code. steps = list of (plain-text step title, [board lines], narration)."""
    sol = [["<div class='ttl'>Ans. to the Q. No. %s</div>" % no] + steps[0][1]] + [s[1] for s in steps[1:]]
    data = 'const SOL=%s;\nconst N=%s;\nconst T=%s;' % (json.dumps(sol), json.dumps([s[2] for s in steps]), json.dumps([s[0] for s in steps]))
    lesson(folder=folder, tag=tag or 'AMIE Apr 2024 Q' + no, marks=marks, topic=topic, title=title, meta=title + '. AMIE Mathematics-I April 2024.',
           h1=title, real=real, hint=hint, aria=aria, card=title, data=data, draw=draw)

# ---------------------------------------------------------------- Q1(a)
q2('1(a)', 'a24-continuity-three-pieces', 7, 'Continuity', 'Continuity and differentiability at x = 2 of a function made of three pieces',
 'a road built from three pieces: do the pieces join at x = 2, and is the join smooth or a corner?',
 'win(0,3,-5,15);frame();clipOn();plot(x=>x<=0?NaN:x<=1?5*x-4:x<=2?4*x*x-3*x:3*x+4,wire,4,false);pt(2,10,red,false,"x = 2");c.restore();tx("pieces: 5x-4, 4x^2-3x, 3x+4",14,28,ink,13);\n',
 'The graph of the three pieces. The point x = 2 is marked.', 'Graph of a function made of three pieces',
 [('The question', ["<u>Given:</u> f(x) = 5x &minus; 4 for 0 &lt; x &le; 1; &nbsp; 4x&sup2; &minus; 3x for 1 &lt; x &le; 2; &nbsp; 3x + 4 for x &gt; 2.", "<u>To discuss:</u> continuity and differentiability at x = 2, and to sketch the graph."],
   'Welcome. This function is built from three pieces, like a road made of three sections. At x equals two, the second piece ends and the third begins. We ask two things: do the pieces meet, and if they meet, do they join smoothly or with a corner?'),
  ('Continuity at x = 2', ["<u>(i) Continuity:</u> f(2) = 4(2)&sup2; &minus; 3(2) = 10.", "LHL = lim<sub>x&rarr;2&minus;</sub> (4x&sup2; &minus; 3x) = 16 &minus; 6 = 10", "RHL = lim<sub>x&rarr;2+</sub> (3x + 4) = 6 + 4 = 10", "LHL = RHL = f(2), so f is <b>continuous</b> at x = 2."],
   'Step one. The value at two is four times four, minus six, which is ten. Coming from the left, the second piece gives ten. Coming from the right, the third piece gives six plus four, also ten. All three agree, so the road has no gap at x equals two.'),
  ('Differentiability at x = 2', ["<u>(ii) Differentiability:</u> the slope of the left piece is 8x &minus; 3, of the right piece is 3.", eq('Lf&prime;(2) = 8(2) &minus; 3 = 13, &nbsp; Rf&prime;(2) = 3', 1),
    "(Check by limits: Lf&prime;(2) = lim<sub>h&rarr;0&minus;</sub> [4(2+h)&sup2; &minus; 3(2+h) &minus; 10]/h = lim (13 + 4h) = 13.)"],
   'Step two. Now the slopes. The left piece has slope eight x minus three, which is thirteen at x equals two. The right piece is a straight line with slope three. Thirteen is not equal to three.'),
  ('Answer and graph', ["From (1), Lf&prime;(2) &ne; Rf&prime;(2).", box('f is continuous but <b>not differentiable</b> at x = 2 (a corner).'),
    "<u>Graph:</u> line from (0, &minus;4) to (1, 1); parabola from (1, 1) to (2, 10); then the line y = 3x + 4. (At x = 1 the pieces meet at 1 with slope 5 on both sides.)"],
   'Step three. The slopes differ, so there is a sharp corner at x equals two. The function is continuous but not differentiable there. The graph is a line, then a parabola, then a steeper-to-gentler line, joined at one and at two.')])

# ---------------------------------------------------------------- Q1(b)
q2('1(b)', 'a24-leibnitz-sin-arcsin', 7, 'Successive differentiation', "Leibnitz's theorem for y = sin(m sin&minus;1x)",
 'a wave drawn on the angle sin&minus;1x instead of on x: one equation links all its derivatives, and Leibnitz&rsquo;s theorem builds that link for every order n.',
 'win(-1.1,1.1,-1.4,1.4);frame();clipOn();plot(x=>Math.abs(x)<=1?Math.sin(3*Math.asin(x)):NaN,wire,4,false);c.restore();tx("y = sin(m sin^-1 x), drawn for m = 3",14,28,ink,13);\n',
 'The curve for m = 3. Other values of m give other waves, all with the same equation.', 'Graph of sin(3 arcsin x)',
 [('Theorem', ["<u>Leibnitz&rsquo;s theorem:</u> (uv)<sub>n</sub> = u<sub>n</sub>v + <sup>n</sup>C<sub>1</sub>u<sub>n&minus;1</sub>v<sub>1</sub> + <sup>n</sup>C<sub>2</sub>u<sub>n&minus;2</sub>v<sub>2</sub> + &hellip; + uv<sub>n</sub>", "<u>Given:</u> y = sin(m sin<sup>&minus;1</sup>x).", "<u>To find:</u> (1 &minus; x&sup2;)y<sub>n+2</sub> &minus; (2n + 1)x y<sub>n+1</sub> + (m&sup2; &minus; n&sup2;)y<sub>n</sub>."],
   'Welcome. Leibnitz\'s theorem gives the n th derivative of a product, with binomial coefficients. Our function is sine of m times inverse sine of x. We will first find one equation joining y, y one and y two, then differentiate it n times with Leibnitz.'),
  ('First derivative', ["<u>Solution:</u> y<sub>1</sub> = cos(m sin<sup>&minus;1</sup>x) &middot; " + fr('m', '&radic;(1 &minus; x&sup2;)'), eq('&radic;(1 &minus; x&sup2;) y<sub>1</sub> = m cos(m sin<sup>&minus;1</sup>x)', 1)],
   'Step one. Differentiate once. The derivative of inverse sine x is one over root one minus x squared. So y one times root one minus x squared equals m cosine of m inverse sine x.'),
  ('Second derivative', ["Differentiating (1):", eq('&radic;(1 &minus; x&sup2;) y<sub>2</sub> &minus; ' + fr('x y<sub>1</sub>', '&radic;(1 &minus; x&sup2;)') + ' = &minus;' + fr('m&sup2; sin(m sin<sup>&minus;1</sup>x)', '&radic;(1 &minus; x&sup2;)')),
    "Multiplying by &radic;(1 &minus; x&sup2;) and using y = sin(m sin<sup>&minus;1</sup>x):", eq('(1 &minus; x&sup2;)y<sub>2</sub> &minus; x y<sub>1</sub> + m&sup2; y = 0', 2)],
   'Step two. Differentiate again and multiply by root one minus x squared. The sine becomes y, and we get one minus x squared times y two, minus x y one, plus m squared y, equals zero.'),
  ('Differentiate n times', ["Apply Leibnitz&rsquo;s theorem to each term of (2):", "(1 &minus; x&sup2;)y<sub>2</sub> &nbsp;&rarr;&nbsp; (1 &minus; x&sup2;)y<sub>n+2</sub> + n(&minus;2x)y<sub>n+1</sub> + " + fr('n(n &minus; 1)', '2') + "(&minus;2)y<sub>n</sub>",
    "&minus;x y<sub>1</sub> &nbsp;&rarr;&nbsp; &minus;x y<sub>n+1</sub> &minus; n y<sub>n</sub>", "m&sup2;y &nbsp;&rarr;&nbsp; m&sup2;y<sub>n</sub>"],
   'Step three. Apply Leibnitz to each term. For one minus x squared times y two, we get three terms, because the second derivative of one minus x squared is just minus two. For minus x times y one, we get two terms. And m squared y simply becomes m squared y n.'),
  ('Collect', ["Adding,", eq('(1 &minus; x&sup2;)y<sub>n+2</sub> &minus; (2n + 1)x y<sub>n+1</sub> + [m&sup2; &minus; n(n &minus; 1) &minus; n] y<sub>n</sub> = 0'), box('(1 &minus; x&sup2;)y<sub>n+2</sub> &minus; (2n + 1)x y<sub>n+1</sub> + (m&sup2; &minus; n&sup2;)y<sub>n</sub> = <b>0</b>')],
   'Step four. Add the three pieces. The y n terms give m squared minus n times n minus one, minus n, which is m squared minus n squared. So the whole expression equals zero.')])

# ---------------------------------------------------------------- Q1(c)
q2('1(c)', 'a24-cycloid-derivative', 6, 'Differentiation', 'Derivative of a parametric curve: the cycloid x = a(t &minus; sin t), y = a(1 &minus; cos t)',
 'a pebble stuck in a rolling wheel traces this curve, the cycloid. Its slope at any moment is found from how x and y each change with the turning angle t.',
 'const a=1,tt=Math.PI+2.2*Math.sin(performance.now()/1500),X=t=>a*(t-Math.sin(t)),Y=t=>a*(1-Math.cos(t));win(-0.5,7,-1.8,3.9);frame();clipOn();\n'
 'c.strokeStyle=wire;c.lineWidth=4;c.setLineDash([]);c.beginPath();for(let i=0;i<=300;i++){const t=2*Math.PI*i/300;i?c.lineTo(GX(X(t)),GY(Y(t))):c.moveTo(GX(X(t)),GY(Y(t)))}c.stroke();\n'
 'const m=1/Math.tan(tt/2);ln2(X(tt)-1,Y(tt)-m,X(tt)+1,Y(tt)+m,red,2.5,true);pt(X(tt),Y(tt),ink,false);c.restore();tx("slope = cot(t/2) = "+m.toFixed(2)+"   (t = "+tt.toFixed(2)+")",14,28,ink,13);\n',
 'One arch of the cycloid (a = 1). The point moves; the dashed tangent has slope cot(t/2).', 'One arch of a cycloid with a moving tangent',
 [('The question', ["<u>Given:</u> x = a(t &minus; sin t), &nbsp; y = a(1 &minus; cos t).", "<u>To find:</u> dy/dx."],
   'Welcome. A pebble stuck in a rolling wheel draws this curve, called the cycloid. Both x and y depend on the angle t that the wheel has turned. To find the slope dy by dx, we find how fast y changes with t, how fast x changes with t, and divide.'),
  ('dx/dt and dy/dt', ["<u>Solution:</u> Differentiating w.r.t. t,", eq(fr('dx', 'dt') + ' = a(1 &minus; cos t), &nbsp; ' + fr('dy', 'dt') + ' = a sin t', 1)],
   'Step one. Differentiate each with respect to t. The derivative of t minus sine t is one minus cosine t. The derivative of one minus cosine t is sine t. So d x by d t is a times one minus cosine t, and d y by d t is a sine t.'),
  ('Divide', ["By the chain rule, from (1),", eq(fr('dy', 'dx') + ' = ' + fr('dy/dt', 'dx/dt') + ' = ' + fr('a sin t', 'a(1 &minus; cos t)') + ' = ' + fr('sin t', '1 &minus; cos t')),
    "Using sin t = 2 sin(t/2)cos(t/2) and 1 &minus; cos t = 2 sin&sup2;(t/2):", eq(fr('dy', 'dx') + ' = ' + fr('2 sin(t/2) cos(t/2)', '2 sin&sup2;(t/2)') + ' = cot(t/2)', 2)],
   'Step two. Divide. The a cancels, leaving sine t over one minus cosine t. Now use the half-angle forms: sine t is two sine half t cosine half t, and one minus cosine t is two sine squared half t. After cancelling, we get cotangent of t over two.'),
  ('Answer', [box(fr('dy', 'dx') + ' = <b>' + 'cot(t/2)</b>, &nbsp; or &nbsp; ' + fr('sin t', '1 &minus; cos t'))],
   'Step three. The answer: d y by d x equals cotangent of t over two. In the picture, the dashed line is the tangent, and its slope matches this value at every moment.')])

# ---------------------------------------------------------------- Q2(a)
q2('2(a)', 'a24-cauchy-mvt', 7, 'Mean value theorems', "Verify Cauchy&rsquo;s mean value theorem for f(x) = x&sup2; &minus; 2x + 3 and g(x) = x&sup3; &minus; 7x&sup2; + 26x &minus; 5 on [&minus;1, 1]",
 'two things changing together along a journey: the ratio of the total changes equals the ratio of the speeds at some moment c in between.',
 'const f=x=>x*x-2*x+3,g=x=>x*x*x-7*x*x+26*x-5,cc=(-13+Math.sqrt(181))/6,sl=(2*cc-2)/(3*cc*cc-14*cc+26);win(-45,20,0,7);frame();clipOn();\n'
 'c.strokeStyle=wire;c.lineWidth=4;c.setLineDash([]);c.beginPath();for(let i=0;i<=200;i++){const x=-1+2*i/200;i?c.lineTo(GX(g(x)),GY(f(x))):c.moveTo(GX(g(x)),GY(f(x)))}c.stroke();\n'
 'if(st>=2)ln2(g(-1),f(-1),g(1),f(1),red,2,true);if(st>=3)ln2(g(cc)-25,f(cc)-25*sl,g(cc)+25,f(cc)+25*sl,good,2,true);\n'
 'pt(g(-1),f(-1),ink,false,"x = -1");pt(g(1),f(1),ink,false,"x = 1");if(st>=3)pt(g(cc),f(cc),good,false,"c");c.restore();tx("curve (g(x), f(x)) for x from -1 to 1",14,28,ink,13);if(st>=2)tx("chord slope = -4/54 = -2/27",14,48,red,13);\n',
 'The curve (g(x), f(x)). The red chord joins the two ends; at c the green tangent is parallel to it.', 'The curve traced by g and f with chord and parallel tangent',
 [('Statement', ["<u>Cauchy&rsquo;s mean value theorem:</u> if f, g are continuous on [a, b], differentiable on (a, b) and g&prime;(x) &ne; 0, there is c in (a, b) with", eq(fr('f(b) &minus; f(a)', 'g(b) &minus; g(a)') + ' = ' + fr('f&prime;(c)', 'g&prime;(c)')),
    "<u>Given:</u> f(x) = x&sup2; &minus; 2x + 3, &nbsp; g(x) = x&sup3; &minus; 7x&sup2; + 26x &minus; 5, &nbsp; [a, b] = [&minus;1, 1]."],
   'Welcome. Think of f and g as two quantities changing along a journey. Cauchy\'s theorem says the ratio of the total changes in f and g equals the ratio of their speeds at some moment c in between. In the picture, plot g along the horizontal and f along the vertical. The theorem says some tangent is parallel to the chord joining the two ends.'),
  ('Conditions', ["<u>Solution:</u> f and g are polynomials, so both are continuous on [&minus;1, 1] and differentiable on (&minus;1, 1).", eq('f&prime;(x) = 2x &minus; 2, &nbsp; g&prime;(x) = 3x&sup2; &minus; 14x + 26', 1),
    "g&prime;(x) has discriminant 196 &minus; 312 &lt; 0, so g&prime;(x) &gt; 0 and g&prime;(x) &ne; 0 on the interval."],
   'Step one. Check the conditions. Both are polynomials, so they are continuous and differentiable. The derivative of g is three x squared minus fourteen x plus twenty six. Its discriminant is negative, so it never vanishes. All conditions hold.'),
  ('Left side', ["f(1) = 1 &minus; 2 + 3 = 2, &nbsp; f(&minus;1) = 1 + 2 + 3 = 6", "g(1) = 1 &minus; 7 + 26 &minus; 5 = 15, &nbsp; g(&minus;1) = &minus;1 &minus; 7 &minus; 26 &minus; 5 = &minus;39",
    eq(fr('f(1) &minus; f(&minus;1)', 'g(1) &minus; g(&minus;1)') + ' = ' + fr('2 &minus; 6', '15 + 39') + ' = ' + fr('&minus;4', '54') + ' = &minus;' + fr('2', '27'), 2)],
   'Step two. Compute the end values. f of one is two and f of minus one is six. g of one is fifteen and g of minus one is minus thirty nine. The ratio of changes is minus four over fifty four, which is minus two over twenty seven. This is the slope of the red chord.'),
  ('Find c', ["We need c with &nbsp; " + fr('f&prime;(c)', 'g&prime;(c)') + " = &minus;" + fr('2', '27') + ". From (1),", eq(fr('2c &minus; 2', '3c&sup2; &minus; 14c + 26') + ' = &minus;' + fr('2', '27')), eq('27(2c &minus; 2) = &minus;2(3c&sup2; &minus; 14c + 26) &nbsp;' + IM + ' &nbsp; 3c&sup2; + 13c &minus; 1 = 0', 3),
    eq('c = ' + fr('&minus;13 &plusmn; &radic;181', '6') + ' &nbsp;&asymp;&nbsp; 0.0756 &nbsp; or &nbsp; &minus;4.409')],
   'Step three. Set the ratio of the derivatives equal to minus two over twenty seven and cross-multiply. After simplifying we get three c squared plus thirteen c minus one equals zero. The quadratic formula gives c equals minus thirteen plus or minus root one eighty one, over six.'),
  ('Verified', ["c = 0.0756 lies in (&minus;1, 1); the other root &minus;4.409 does not.", box('A point c = (&minus;13 + &radic;181)/6 &asymp; 0.0756 in (&minus;1, 1) satisfies the theorem. <b>Cauchy&rsquo;s theorem is verified.</b>')],
   'Step four. Only the root zero point zero seven five six lies between minus one and one. At that c, the tangent to the curve is parallel to the chord, as the green line shows. Cauchy\'s theorem is verified.')])

# ---------------------------------------------------------------- Q2(c)
q2('2(c)', 'a24-limit-power-infinity', 6, 'Limits', 'Limit of (x + e<sup>x</sup>)<sup>2/x</sup> as x tends to infinity',
 'a quantity raised to a power that shrinks while its base grows: which effect wins in the end?',
 'win(1,14,6,15);frame();clipOn();plot(x=>Math.pow(x+Math.exp(x),2/x),wire,4,false);ln2(1,Math.E*Math.E,14,Math.E*Math.E,red,2,true);c.restore();tx("y = (x + e^x)^(2/x),  dashed: e^2 = 7.389",14,28,ink,13);\n',
 'The curve settles down to the dashed line y = e&sup2; as x grows.', 'Graph of (x + e^x)^(2/x) approaching e squared',
 [('The question', ["<u>To evaluate:</u> &nbsp; L = lim<sub>x&rarr;&infin;</sub> (x + e<sup>x</sup>)<sup>2/x</sup>.", "The form is &infin;<sup>0</sup>, so take logarithms."],
   'Welcome. The base x plus e to the x grows without limit, while the power two over x shrinks to zero. Infinity to the power zero is an indeterminate form, so we cannot just guess. The standard trick is to take the logarithm. Watch the curve: it settles down to a flat line.'),
  ('Take the log', ["ln L = lim<sub>x&rarr;&infin;</sub> " + fr('2 ln(x + e<sup>x</sup>)', 'x') + " &nbsp; (&infin;/&infin; form)"],
   'Step one. Take the natural log. Then the power comes down in front: ln L is the limit of two times ln of x plus e to the x, divided by x. This is now infinity over infinity, so L\'Hopital\'s rule applies.'),
  ("L'Hopital", ["Differentiating top and bottom,", eq('ln L = lim ' + fr('2(1 + e<sup>x</sup>)/(x + e<sup>x</sup>)', '1') + ' = 2 lim ' + fr('1 + e<sup>x</sup>', 'x + e<sup>x</sup>'), 1),
    "Dividing top and bottom by e<sup>x</sup>:", eq('= 2 lim ' + fr('e<sup>&minus;x</sup> + 1', 'x e<sup>&minus;x</sup> + 1') + ' = 2 &middot; ' + fr('0 + 1', '0 + 1') + ' = 2', 2)],
   'Step two. Differentiate top and bottom. We get two times one plus e to the x, over x plus e to the x. Divide top and bottom by e to the x. The terms e to the minus x and x e to the minus x both go to zero, leaving two times one over one, which is two.'),
  ('Answer', ["From (2), ln L = 2, &nbsp; so &nbsp; L = e&sup2;.", box('lim<sub>x&rarr;&infin;</sub> (x + e<sup>x</sup>)<sup>2/x</sup> = <b>e&sup2; &asymp; 7.389</b>')],
   'Step three. ln L equals two, so L equals e squared, about seven point three eight nine. The curve in the picture flattens onto exactly that height.')])

for k in L:
    build(k)
print(len(L), 'lessons built')
sys.path.insert(0, here)
from add_ui import patch  # shared lesson UI (add_ui.py itself is not run and not changed)
from a24_pointers import PTR_A24
for k in L:
    patch(k['folder'], PTR_A24[k['folder']])
