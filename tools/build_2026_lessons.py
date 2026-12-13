#!/usr/bin/env python3
"""Builds the 2026-paper lessons (one folder each under lessons/math1/) from tools/lesson_template.html.
Run from the repository root:  python3 tools/build_2026_lessons.py
Each lesson = data (SOL exam-script lines, N narration, T step titles) + draw() code. Edit here, rebuild."""
import os, re, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TPL = open(os.path.join(ROOT, 'tools', 'lesson_template.html')).read()

HEAD = "const ink=css('--ink'),mute=css('--mute'),wire=css('--wire'),good=css('--good'),red=css('--red'),line=css('--line');c.clearRect(0,0,520,520);\n"
GRID3 = "for(let i=-6;i<=6;i+=2){let a=pr([i,-6,-5]),b=pr([i,6,-5]);c.beginPath();c.strokeStyle=line;c.lineWidth=1;c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();a=pr([-6,i,-5]);b=pr([6,i,-5]);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke()}\n"
ROT = "if(playing&&!drag)yaw+=.004;\n"

L = []

def lesson(**k):
    L.append(k)

# ---------------------------------------------------------------- Q1(a)
lesson(folder='continuity-sign', tag='AMIE 2026 Q1(a)', marks=7, topic='Continuity',
 title='Continuity and differentiability of |x|/x: voice lesson with BUET-pattern solution',
 meta='Interactive graph lesson on continuity and differentiability of f(x)=|x|/x at x=0: a jump discontinuity. Hear an English teacher and watch the BUET-style solution appear line by line. Based on AMIE Mathematics-I 2026 Q1(a).',
 h1='Can you draw across a jump? Continuity and differentiability of |x|/x',
 real='a sign that only says which side of home you are on: +1 on the right, &minus;1 on the left. At home itself (x = 0) there is no answer, and a graph with a jump cannot be drawn without lifting the pencil.',
 hint='The dot slides along the graph. Watch what happens as it passes x = 0.', aria='Graph of y equals absolute x over x, with a jump at zero',
 card='Continuity and differentiability of |x|/x (a jump you cannot cross)',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 1(a)</div>","<u>Given:</u> f(x) = |x| / x, &nbsp; x &ne; 0.","<u>To discuss:</u> continuity and differentiability of f at x = 0, and to sketch the graph."],
["<u>Solution:</u> By the definition of |x|,",eq("f(x) = 1 &nbsp; for x &gt; 0",1),eq("f(x) = &minus;1 &nbsp; for x &lt; 0",2),"At x = 0 the function is not defined."],
["<u>(i) Continuity at x = 0:</u> a function can be continuous at a point only if it has a value there. Here f(0) does not exist.",TH+" f is <b>not continuous</b> at x = 0."],
["Moreover, from (1) and (2),","left-hand limit = lim<sub>x&rarr;0&minus;</sub> f(x) = &minus;1","right-hand limit = lim<sub>x&rarr;0+</sub> f(x) = 1","Since &minus;1 &ne; 1, lim<sub>x&rarr;0</sub> f(x) does not exist: a <b>jump discontinuity</b>."],
["<u>(ii) Differentiability at x = 0:</u> a function must be continuous at a point to be differentiable there. Here f is not continuous at 0 and f(0) does not exist, so f&prime;(0) = lim (f(h) &minus; f(0))/h cannot even be formed.",TH+" f is <b>not differentiable</b> at x = 0. (For x &ne; 0, f&prime;(x) = 0.)"],
["<u>Graph:</u> the line y = 1 for x &gt; 0 and the line y = &minus;1 for x &lt; 0, with open circles at (0, 1) and (0, &minus;1).","<div class='box'><b>Ans.</b> f is neither continuous nor differentiable at x = 0.</div>"]];
const N=[
"Welcome. Think of a sign that only tells you which side of home you are on: plus one if you are on the right, minus one if you are on the left. That is the function absolute x over x. Watch the dot: it slides along the graph, and the moment it crosses home, the height jumps. Can we call such a function continuous, or differentiable?",
"Step one. Remove the absolute value sign. For x positive, absolute x is x, so the function is one. For x negative, absolute x is minus x, so the function is minus one. At x equals zero the formula would divide by zero, so the function has no value at all.",
"Step two. For continuity at a point, the function must at least have a value there. Here f of zero does not exist. So the function is not continuous at zero. In the graph, this is the open circle: the point is missing.",
"Step three. Look at the limits. Coming from the left, the height is minus one. Coming from the right, the height is plus one. The two sides disagree, so the limit does not exist. This is a jump, and you would have to lift your pencil to draw it.",
"Step four. Differentiability needs continuity first. A graph with a jump has no single tangent at the jump. Also the slope formula needs f of zero, which does not exist. So the function is not differentiable at zero. Away from zero, the graph is flat, so the slope is zero.",
"Step five. The graph is two flat lines, one at height one for positive x, and one at height minus one for negative x, with open circles at zero. So the answer: not continuous, and not differentiable at x equals zero."];
const T=["Welcome: which side of home?","Part 1: remove the modulus","Part 2: continuity","Part 3: the two limits","Part 4: differentiability","Part 5: the graph and answer"];''',
 draw=r'''win(-3,3,-2.2,2.2);frame();
const xv=2.6*Math.sin(performance.now()/1300),fv=xv>0?1:-1;
clipOn();
if(st>=1){plot(()=>-1,good,4,false,-3,-.001);plot(()=>1,wire,4,false,.001,3)}
c.restore();
if(st>=2){pt(0,1,wire,true);pt(0,-1,good,true)}
if(st>=3){ln2(0,-1,0,1,red,3,true);tx("left limit = -1",GX(-2.9),GY(-1)+22,good,14);tx("right limit = +1",GX(.15),GY(1)-14,wire,14)}
if(Math.abs(xv)>.04)pt(xv,fv,ink,false);
tx("x = "+xv.toFixed(2)+"    f(x) = |x|/x = "+fv,14,28,ink,13);
if(st>=4)tx("f'(x) = 0 for x != 0, but no slope at x = 0",14,52,red,13);
''')

# ---------------------------------------------------------------- Q1(b)
lesson(folder='leibnitz-atan', tag='AMIE 2026 Q1(b)', marks=7, topic='Successive differentiation',
 title="Leibnitz's theorem for ln y = tan^-1 x: voice lesson with BUET-pattern solution",
 meta="Interactive lesson using Leibnitz's theorem to build a recurrence for the derivatives of y = e^(arctan x), with live numeric checks. Hear an English teacher and watch the BUET-style solution appear line by line. Based on AMIE Mathematics-I 2026 Q1(b).",
 h1="Leibnitz's theorem: one rule that gives every derivative of e<sup>tan&#8315;&sup1;x</sup>",
 real='a quantity whose growth rate is tied to an angle. Finding the 2nd, 5th or 20th derivative one by one is endless work. <b>Leibnitz&rsquo;s theorem</b> turns the job into a recurrence: each derivative is built from the two before it.',
 hint='The dot moves along the curves; the numbers in the corner check each relation live.', aria='Graphs of y equals e to the arctan x and its first two derivatives',
 card="Leibnitz's theorem: a recurrence for the derivatives of e^(tan&#8315;&sup1;x)",
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 1(b)</div>","<u>Given:</u> ln y = tan<sup>&minus;1</sup> x.","<u>To find:</u> y<sub>n+2</sub> by Leibnitz's theorem."],
["<u>Solution:</u> ln y = tan<sup>&minus;1</sup>x &nbsp;"+IM+"&nbsp; y = e<sup>tan&minus;1 x</sup>. Differentiating,",eq("y<sub>1</sub> = "+f("y","1 + x&sup2;")+" &nbsp;"+IM+"&nbsp; (1 + x&sup2;) y<sub>1</sub> = y",1)],
["<u>Leibnitz:</u> (uv)<sub>n</sub> = u<sub>n</sub>v + <sup>n</sup>C<sub>1</sub>u<sub>n&minus;1</sub>v<sub>1</sub> + <sup>n</sup>C<sub>2</sub>u<sub>n&minus;2</sub>v<sub>2</sub> + &hellip;","Differentiating (1) n times, with u = y<sub>1</sub>, v = 1 + x&sup2; (v<sub>1</sub> = 2x, v<sub>2</sub> = 2, v<sub>3</sub> = 0):",eq("(1+x&sup2;)y<sub>n+1</sub> + n(2x)y<sub>n</sub> + "+f("n(n&minus;1)","2")+"(2)y<sub>n&minus;1</sub> = y<sub>n</sub>",2)],
["Simplifying (2),",eq("(1 + x&sup2;) y<sub>n+1</sub> + (2nx &minus; 1) y<sub>n</sub> + n(n&minus;1) y<sub>n&minus;1</sub> = 0",3)],
["Replacing n by (n + 1) in (3),",eq("(1+x&sup2;) y<sub>n+2</sub> + {2(n+1)x &minus; 1} y<sub>n+1</sub> + n(n+1) y<sub>n</sub> = 0"),TH,eq("<b>y<sub>n+2</sub> = "+f("{1 &minus; 2(n+1)x} y<sub>n+1</sub> &minus; n(n+1) y<sub>n</sub>","1 + x&sup2;")+"</b>")],
["<u>Check (n = 0):</u> (1+x&sup2;)y<sub>2</sub> + (2x &minus; 1)y<sub>1</sub> = 0. Directly, y<sub>1</sub> = "+f("y","1+x&sup2;")+", y<sub>2</sub> = "+f("y(1 &minus; 2x)","(1+x&sup2;)&sup2;")+", so (1+x&sup2;)y<sub>2</sub> = &minus;(2x &minus; 1)y<sub>1</sub> &nbsp; &#10003;"]];
const N=[
"Welcome. Suppose a quantity y grows according to an angle, like y equals e to the power of the angle whose tangent is x. We want all its derivatives, however high. Finding each separately would take forever. Leibnitz's theorem gives a rule that links each derivative to the two before it. The curves show y, and its first and second derivatives.",
"Step one. Since the log of y equals inverse tangent of x, y equals e to the power inverse tangent x. Differentiate once: y one equals y over one plus x squared. Rearranged, one plus x squared times y one equals y. The numbers in the corner confirm this as the dot moves.",
"Step two. Differentiate this relation n times using Leibnitz's theorem. Take u equal to y one, and v equal to one plus x squared. The derivatives of v are two x, then two, then zero. So only three terms survive, and the right side becomes y sub n.",
"Step three. Move y sub n to the left. We get: one plus x squared times y sub n plus one, plus two n x minus one times y sub n, plus n times n minus one times y sub n minus one, equals zero. This is a recurrence: every derivative is built from the two before it.",
"Step four. We need y sub n plus two. Replace n by n plus one everywhere. Then solving for y sub n plus two gives: one minus two times n plus one times x, times y sub n plus one, minus n times n plus one times y sub n, all over one plus x squared.",
"Step five. Test with n equal to zero. The rule says one plus x squared times y two, plus two x minus one times y one, equals zero. The green number in the corner shows exactly zero as the dot moves, so the rule works."];
const T=["Welcome: an angle in the exponent","Part 1: the first relation","Part 2: Leibnitz's theorem","Part 3: simplify","Part 4: shift n to n+1","Part 5: test with n = 0"];''',
 draw=r'''win(-4,4,-1,5.5);frame();clipOn();
const Y=x=>Math.exp(Math.atan(x)),Y1=x=>Y(x)/(1+x*x),Y2=x=>Y(x)*(1-2*x)/Math.pow(1+x*x,2);
plot(Y,ink,3.5);if(st>=1)plot(Y1,wire,3);if(st>=5)plot(Y2,good,3);c.restore();
const x=3*Math.sin(performance.now()/1500);
pt(x,Y(x),ink,false);if(st>=1)pt(x,Y1(x),wire,false);if(st>=5)pt(x,Y2(x),good,false);
tx("y (black)"+(st>=1?", y1 (orange)":"")+(st>=5?", y2 (green)":""),14,26,ink,13);
tx("x = "+x.toFixed(2),14,48,ink,13);
if(st>=1)tx("(1+x^2)*y1 = "+((1+x*x)*Y1(x)).toFixed(4)+"   y = "+Y(x).toFixed(4),14,72,wire,13);
if(st>=5)tx("(1+x^2)y2 + (2x-1)y1 = "+((1+x*x)*Y2(x)+(2*x-1)*Y1(x)).toFixed(4),14,96,good,13);
''')

# ---------------------------------------------------------------- Q1(c)
lesson(folder='derivative-atan-ratio', tag='AMIE 2026 Q1(c)', marks=6, topic='Differentiation',
 title='Derivative of tan^-1 of a trigonometric fraction: voice lesson with BUET-pattern solution',
 meta='Interactive lesson differentiating f(x)=arctan(2cos2x/(1+sin x)) with the chain and quotient rules, checked against a slope measured from numbers. Hear an English teacher and watch the BUET-style solution appear. Based on AMIE Mathematics-I 2026 Q1(c).',
 h1='Slope of a curve built from layers: the chain rule in action',
 real='the slope of a road at every point. When a function is built in layers (an inverse tangent of a fraction of trig parts), the <b>chain rule</b> peels one layer at a time. We then check the result against a slope measured from numbers. (Solved as printed in the paper: 2cos 2x over 1 + sin x.)',
 hint='The red line is the tangent at the moving dot. The corner numbers compare the formula slope with a slope measured from numbers.', aria='Graph of f and its derivative with a tangent line',
 card='Chain rule: the derivative of tan&#8315;&sup1; of a trigonometric fraction',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 1(c)</div>","<u>Given:</u> f(x) = tan<sup>&minus;1</sup>"+f("2 cos 2x","1 + sin x")+".","<u>To find:</u> f&prime;(x)."],
["<u>Solution:</u> Let g = "+f("2 cos 2x","1 + sin x")+". Then f = tan<sup>&minus;1</sup> g, so",eq("f&prime;(x) = "+f("g&prime;","1 + g&sup2;"),1)],
["By the quotient rule,",eq("g&prime; = "+f("(1 + sin x)(&minus;4 sin 2x) &minus; 2 cos 2x &middot; cos x","(1 + sin x)&sup2;"),2)],
["Also,",eq("1 + g&sup2; = 1 + "+f("4cos&sup2;2x","(1+sin x)&sup2;")+" = "+f("(1 + sin x)&sup2; + 4cos&sup2;2x","(1 + sin x)&sup2;"),3)],
["From (1), (2) and (3), the common factor (1 + sin x)&sup2; cancels:",eq("<b>f&prime;(x) = "+f("&minus;4 sin 2x (1 + sin x) &minus; 2 cos 2x cos x","(1 + sin x)&sup2; + 4cos&sup2;2x")+"</b>")],
["<u>Check:</u> at x = 0.5, f&prime;(0.5) = "+f("&minus;5.928","3.356")+" &asymp; &minus;1.766, which agrees with the slope measured from the graph."]];
const N=[
"Welcome. The derivative is the slope of the curve at each point. Here the curve is the inverse tangent of a fraction made of trigonometric parts. We will not simplify the fraction. We will use the chain rule, then check the answer by comparing with a slope measured from numbers. The black curve is f, and the red line is its tangent.",
"Step one. Call the fraction g. Then f is the inverse tangent of g. The derivative of inverse tangent of g is g prime over one plus g squared. So we need two ingredients: g prime, and one plus g squared.",
"Step two. For g prime use the quotient rule: the bottom times the derivative of the top, minus the top times the derivative of the bottom, all over the bottom squared. The top is two cos two x, with derivative minus four sin two x. The bottom is one plus sin x, with derivative cos x.",
"Step three. One plus g squared: put everything over the common bottom. We get one plus sin x all squared, plus four cos squared two x, all over one plus sin x all squared.",
"Step four. Divide. The squared bottoms cancel, and f prime equals minus four sin two x times one plus sin x, minus two cos two x times cos x, all over one plus sin x squared plus four cos squared two x. The orange curve is this formula.",
"Step five. Check it. The number marked slope by formula should match the slope measured from numbers, found by comparing the curve a tiny step to each side of the dot. They agree to many decimal places."];
const T=["Welcome: slope of a layered curve","Part 1: the chain rule","Part 2: quotient rule for g'","Part 3: one plus g squared","Part 4: assemble f'","Part 5: check with numbers"];''',
 draw=r'''win(-2,4,-4,3);frame();clipOn();
const F=x=>Math.atan(2*Math.cos(2*x)/(1+Math.sin(x))),D=x=>(-4*Math.sin(2*x)*(1+Math.sin(x))-2*Math.cos(2*x)*Math.cos(x))/(Math.pow(1+Math.sin(x),2)+4*Math.pow(Math.cos(2*x),2));
plot(F,ink,3.5);if(st>=4)plot(D,wire,3);
const x=1+2.5*Math.sin(performance.now()/1700),m=D(x),y=F(x);
ln2(x-.6,y-.6*m,x+.6,y+.6*m,red,2.5);c.restore();pt(x,y,ink,false);
tx("x = "+x.toFixed(2)+"   f(x) = "+y.toFixed(3),14,26,ink,13);
if(st>=4)tx("slope by formula  f'(x) = "+m.toFixed(4),14,50,wire,13);
if(st>=5)tx("slope by numbers          = "+((F(x+1e-5)-F(x-1e-5))/2e-5).toFixed(4),14,74,good,13);
''')

# ---------------------------------------------------------------- Q2(a)
lesson(folder='rolle-piecewise', tag='AMIE 2026 Q2(a)', marks=7, topic='Mean value theorems',
 title="Rolle's theorem on a piecewise function: voice lesson with BUET-pattern solution",
 meta="Interactive graph lesson: check the conditions of Rolle's theorem for a piecewise function with a corner. Hear an English teacher and watch the BUET-style solution appear line by line. Based on AMIE Mathematics-I 2026 Q2(a).",
 h1="Rolle's theorem: must a smooth road have a flat spot?",
 real='a road that starts and ends at the same height. <b>If it is smooth</b>, it must be perfectly flat somewhere (a hilltop or a valley). If it has a sharp corner, that promise can break.',
 hint='The dot slides along the graph; the red line is the tangent and the corner shows the slope jumping from 2 to &minus;1.', aria='Graph of a piecewise function with a corner at x equals one',
 card="Rolle's theorem: when a smooth road must have a flat spot",
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 2(a)</div>","<u>Given:</u> f(x) = x&sup2; + 1 for 0 &le; x &le; 1; &nbsp; f(x) = 3 &minus; x for 1 &lt; x &le; 2.","<u>To discuss:</u> the applicability of Rolle's theorem on [0, 2]."],
["<u>Rolle's theorem:</u> if (i) f is continuous on [a, b], (ii) f is differentiable on (a, b), (iii) f(a) = f(b), then f&prime;(c) = 0 for some c in (a, b).","Here a = 0, b = 2. &nbsp; f(0) = 0&sup2; + 1 = 1, &nbsp; f(2) = 3 &minus; 2 = 1. &nbsp; So f(0) = f(2). &#10003;"],
["<u>(i) Continuity</u> at x = 1 (the only doubtful point):","LHL = lim<sub>x&rarr;1&minus;</sub>(x&sup2; + 1) = 2, &nbsp; RHL = lim<sub>x&rarr;1+</sub>(3 &minus; x) = 2, &nbsp; f(1) = 2.","All three are equal, so f is continuous at 1, and hence on [0, 2]. &#10003;"],
["<u>(ii) Differentiability</u> at x = 1:",eq("LHD = lim<sub>h&rarr;0&minus;</sub> "+f("f(1+h) &minus; f(1)","h")+" = lim "+f("(1+h)&sup2; + 1 &minus; 2","h")+" = lim (2 + h) = 2"),eq("RHD = lim<sub>h&rarr;0+</sub> "+f("3 &minus; (1+h) &minus; 2","h")+" = &minus;1"),"LHD &ne; RHD, so f is <b>not differentiable</b> at x = 1, which lies inside (0, 2). &#10007;"],
["Condition (ii) fails, so Rolle's theorem is <b>not applicable</b>.","Indeed f&prime;(x) = 2x on (0, 1), which is zero only at x = 0 (not inside), and f&prime;(x) = &minus;1 on (1, 2). So f&prime;(c) = 0 has no solution in (0, 2)."],
["<div class='box'><b>Ans.</b> f is continuous on [0, 2] and f(0) = f(2), but f is not differentiable at x = 1. Hence Rolle's theorem is not applicable.</div>"]];
const N=[
"Welcome. Rolle's theorem says: if a road starts and ends at the same height, and is smooth, then somewhere on it the road must be perfectly flat, at a hilltop or a valley. Here is a road made of two pieces, a parabola and a straight slope. Does the promise hold? We must check every condition.",
"Step one. Rolle's theorem has three conditions on the interval from a to b. The function must be continuous on it, differentiable inside it, and have equal values at the ends. Here a is zero and b is two. The ends: f of zero is one, and f of two is three minus two, which is one. They are equal.",
"Step two. Continuity at the join, x equals one. From the left, x squared plus one tends to two. From the right, three minus x tends to two. And f of one is two. All agree, so the road has no break.",
"Step three. Differentiability at the join. From the left the slope is two. From the right the slope is minus one. They disagree. The road has a sharp corner at x equals one, so there is no tangent there. Differentiability fails.",
"Step four. One condition fails, so Rolle's theorem is not applicable. We can see why no flat spot exists: on the left piece the slope is two x, which is zero only at the very start, and on the right piece the slope is always minus one.",
"Step five. In the picture, the slope jumps from two straight down to minus one at the corner, skipping the value zero. A smooth hilltop would pass through zero slope. A sharp corner can skip it. That is why smoothness matters."];
const T=["Welcome: a road with equal ends","Part 1: the three conditions","Part 2: continuity at the join","Part 3: differentiability at the join","Part 4: not applicable","Part 5: the corner skips zero"];''',
 draw=r'''win(-.5,2.5,0,3);frame();clipOn();
const Fn=x=>x<=1?x*x+1:3-x;
plot(x=>x*x+1,wire,4,false,0,1);plot(x=>3-x,good,4,false,1,2);
ln2(-.5,1,2.5,1,mute,1.5,true);
const x=1+.95*Math.sin(performance.now()/1300),y=Fn(x),m=x<1?2*x:-1;
if(Math.abs(x-1)>.03)ln2(x-.35,y-.35*m,x+.35,y+.35*m,red,3);
c.restore();
pt(0,1,ink,false,"f(0)=1");pt(2,1,ink,false,"f(2)=1");
if(st>=2)pt(1,2,red,false,"(1, 2)");
if(Math.abs(x-1)>.03){pt(x,y,ink,false);tx("x = "+x.toFixed(2)+"   slope = "+m.toFixed(2),14,26,ink,13)}
if(st>=3){tx("slope from the left = 2",14,52,wire,13);tx("slope from the right = -1",14,76,good,13)}
if(st>=4)tx("no point with slope 0 inside (0, 2)",14,100,red,13);
''')

# ---------------------------------------------------------------- Q2(b)
lesson(folder='maclaurin-logistic', tag='AMIE 2026 Q2(b)', marks=7, topic='Series',
 title="Maclaurin's expansion of e^x/(1+e^x): voice lesson with BUET-pattern solution",
 meta="Interactive graph lesson: expand e^x/(1+e^x), an S-shaped logistic curve, by Maclaurin's theorem and watch polynomials hug the curve as terms are added. Hear an English teacher and watch the BUET-style solution appear. Based on AMIE Mathematics-I 2026 Q2(b).",
 h1='Maclaurin series: copying an S-shaped curve near zero',
 real='the S-curve that models population growth, probabilities and how a neuron switches on. <b>Maclaurin&rsquo;s theorem</b> (Taylor at zero) copies it near zero with a simple polynomial, using only its derivatives at zero.',
 hint='The black dot is the true value, the coloured dot is the polynomial&rsquo;s value; the gap is shown in the corner.', aria='Graph of the S-shaped curve with Maclaurin polynomials',
 card="Maclaurin series: copying the S-curve e<sup>x</sup>/(1+e<sup>x</sup>)",
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 2(b)</div>","<u>Given:</u> f(x) = "+f("e<sup>x</sup>","1 + e<sup>x</sup>")+".","<u>To find:</u> its expansion by Maclaurin's theorem."],
["<u>Maclaurin's theorem:</u>",eq("f(x) = f(0) + x f&prime;(0) + "+f("x&sup2;","2!")+" f&Prime;(0) + "+f("x&sup3;","3!")+" f&#8244;(0) + &hellip;",1),"Here f(0) = "+f("1","1 + 1")+" = <b>1/2</b>."],
["f&prime;(x) = "+f("e<sup>x</sup>","(1+e<sup>x</sup>)&sup2;")+" &nbsp;"+IM+"&nbsp; f&prime;(0) = 1/4","f&Prime;(x) = "+f("e<sup>x</sup>(1 &minus; e<sup>x</sup>)","(1+e<sup>x</sup>)&sup3;")+" &nbsp;"+IM+"&nbsp; f&Prime;(0) = 0","f&#8244;(x) = "+f("e<sup>x</sup>(1 &minus; 4e<sup>x</sup> + e<sup>2x</sup>)","(1+e<sup>x</sup>)<sup>4</sup>")+" &nbsp;"+IM+"&nbsp; f&#8244;(0) = "+f("&minus;2","16")+" = &minus;1/8"],
["Putting these in (1),",eq("f(x) = "+f("1","2")+" + x("+f("1","4")+") + "+f("x&sup2;","2")+"(0) + "+f("x&sup3;","6")+"(&minus;"+f("1","8")+") + &hellip;")],
[TH+" the expansion is",eq("<b>"+f("e<sup>x</sup>","1 + e<sup>x</sup>")+" = "+f("1","2")+" + "+f("x","4")+" &minus; "+f("x&sup3;","48")+" + &hellip;</b>",2),"<div class='box'>(The next non-zero term is x<sup>5</sup>/480.)</div>"],
["<u>Check:</u> at x = 0.5: true value 0.62246; &nbsp; 1/2 + 0.125 &minus; 0.00260 = 0.62240. &nbsp; The gap is already about 0.00006."]];
const N=[
"Welcome. This S shaped curve appears everywhere: population growth, probabilities, even how a neuron fires. We want a simple polynomial copy of it near zero. Maclaurin's theorem is Taylor's theorem centred at zero. Watch the moving dot: the true value, and the polynomial value.",
"Step one. Maclaurin's theorem writes the function as f of zero, plus x times f prime of zero, plus x squared over two factorial times f double prime of zero, and so on. At zero, e to the zero is one, so f of zero is one over one plus one, which is one half.",
"Step two. Differentiate. The first derivative at zero is one quarter. The second derivative has a factor one minus e to the x, which is zero at zero, so it is zero. The third derivative at zero is minus one eighth.",
"Step three. Put them in. One half, plus x over four, plus zero, plus x cubed over six times minus one eighth, which is minus x cubed over forty eight. See the cubic copy bending to follow the S shape better than the straight line.",
"Step four. So the expansion is one half plus x over four minus x cubed over forty eight, and so on. The next non zero term is x to the fifth over four hundred eighty. Adding it makes the copy accurate over an even wider stretch.",
"Step five. A check at x equals zero point five. The true value is zero point six two two four six. The polynomial gives zero point six two two four. The gap is tiny, and gets tinier with more terms."];
const T=["Welcome: the S-curve","Part 1: Maclaurin's formula","Part 2: derivatives at zero","Part 3: substitute","Part 4: the expansion","Part 5: check with a number"];''',
 draw=r'''win(-5,5,-.25,1.25);frame();clipOn();
const F=x=>1/(1+Math.exp(-x)),Tp=[x=>.5+x/4,x=>.5+x/4-x*x*x/48,x=>.5+x/4-x*x*x/48+Math.pow(x,5)/480],lvl=st<=2?0:(st==3?1:2),cols=[wire,good,red];
plot(F,ink,3.5);
if(st>=1)for(let k=0;k<=lvl;k++)plot(Tp[k],cols[k],k==lvl?4:1.6,k!=lvl);
c.restore();
const x=2.4*Math.sin(performance.now()/1500);pt(x,F(x),ink,false);
tx("x = "+x.toFixed(2)+"   true f(x) = "+F(x).toFixed(5),14,26,ink,13);
if(st>=1){pt(x,Tp[lvl](x),cols[lvl],false);tx("gap = "+Math.abs(F(x)-Tp[lvl](x)).toFixed(5),14,50,cols[lvl],13)}
''')

# ---------------------------------------------------------------- Q2(c)
lesson(folder='limit-lhopital', tag='AMIE 2026 Q2(c)', marks=6, topic='Limits',
 title="L'Hopital's rule for a limit of the form infinity minus infinity: voice lesson with BUET-pattern solution",
 meta="Interactive graph lesson: evaluate the limit as x tends to 2 of 1/ln(x-1) - 1/(x-2) using L'Hopital's rule twice, and watch the graph squeeze towards 1/2 at a missing point. Hear an English teacher and watch the BUET-style solution appear. Based on AMIE Mathematics-I 2026 Q2(c).",
 h1="L&rsquo;H&ocirc;pital&rsquo;s rule: finding the height of a hole in a graph",
 real='a formula that breaks down at one point (two huge terms fighting each other) while the graph around it is perfectly calm. <b>L&rsquo;H&ocirc;pital&rsquo;s rule</b> finds the height the graph is heading to.',
 hint='The dot approaches x = 2 from both sides; the dashed line is the limit.', aria='Graph of one over log of x minus one, minus one over x minus two, with a hole at x equals two',
 card="L'H&ocirc;pital's rule: the height of a hole in a graph",
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 2(c)</div>","<u>To evaluate:</u>",eq("lim<sub>x&rarr;2</sub> [ "+f("1","ln(x &minus; 1)")+" &minus; "+f("1","x &minus; 2")+" ]")],
["At x = 2, ln(x &minus; 1) = ln 1 = 0, so both terms blow up: the form is &infin; &minus; &infin;. Combining,",eq("L = lim<sub>x&rarr;2</sub> "+f("(x &minus; 2) &minus; ln(x &minus; 1)","(x &minus; 2) ln(x &minus; 1)")+" &nbsp; (form "+f("0","0")+")",1)],
["Applying L'H&ocirc;pital's rule (numerator&prime; = 1 &minus; "+f("1","x&minus;1")+" = "+f("x&minus;2","x&minus;1")+"; denominator&prime; = ln(x&minus;1) + "+f("x&minus;2","x&minus;1")+"),",eq("L = lim "+f("(x&minus;2)/(x&minus;1)","ln(x&minus;1) + (x&minus;2)/(x&minus;1)")+" = lim "+f("x &minus; 2","(x&minus;1) ln(x&minus;1) + (x &minus; 2)")+" &nbsp; (again "+f("0","0")+")",2)],
["Applying the rule again: numerator&prime; = 1; denominator&prime; = ln(x&minus;1) + 1 + 1.",eq("L = lim<sub>x&rarr;2</sub> "+f("1","ln(x&minus;1) + 2")+" = "+f("1","0 + 2")+" = "+f("1","2"))],
["<div class='box'><b>Ans.</b> The limit is <b>1/2</b>.</div>"],
["<u>Check:</u> g(2.01) = 0.4992 and g(1.99) = 0.5008. Both sides close in on 0.5."]];
const N=[
"Welcome. Sometimes a formula breaks down at one point, yet the graph around it is perfectly well behaved. Here, at x equals two, both pieces blow up, one to plus infinity and one to minus infinity, so their difference cannot be read directly. The black curve has a hole at two. What height does it head towards?",
"Step one. At x equals two, the log of x minus one is the log of one, which is zero, so both fractions blow up. This is infinity minus infinity. Combine into one fraction: x minus two, minus the log of x minus one, all over x minus two times the log of x minus one. Now top and bottom both tend to zero.",
"Step two. L'Hôpital's rule says: for zero over zero, differentiate top and bottom separately. The top becomes x minus two over x minus one. The bottom becomes the log of x minus one, plus x minus two over x minus one. Tidy up, and we again have zero over zero.",
"Step three. Apply the rule once more. The top becomes one. The bottom becomes the log of x minus one, plus one plus one. At x equals two, the log is zero, so the bottom is two. The limit is one over two.",
"Step four. So the limit is one half. In the picture, the dot approaches x equals two from both sides, and the height squeezes towards the dashed line at one half, even though the point itself is missing.",
"Step five. Numbers confirm it. At x equals two point zero one the value is zero point four nine nine two. At one point nine nine, it is zero point five zero zero eight. Both sides close in on one half."];
const T=["Welcome: a hole in the graph","Part 1: infinity minus infinity","Part 2: first L'Hopital","Part 3: second L'Hopital","Part 4: the limit","Part 5: check with numbers"];''',
 draw=r'''win(1.1,2.9,0,1.2);frame();clipOn();
const G=x=>1/Math.log(x-1)-1/(x-2);
plot(G,ink,3.5);ln2(1.1,.5,2.9,.5,good,1.5,true);c.restore();
pt(2,.5,good,true,"limit = 1/2");
const h=.6*Math.sin(performance.now()/1200);
if(Math.abs(h)>.004){const x=2+h;pt(x,G(x),wire,false);tx("x = "+x.toFixed(3)+"   g(x) = "+G(x).toFixed(4),14,28,ink,13)}
tx("g(x) = 1/ln(x-1) - 1/(x-2)",14,52,mute,13);
if(st>=4)tx("heights squeeze to 0.5 from both sides",14,76,good,13);
''')

# ---------------------------------------------------------------- Q4(a)
lesson(folder='tangent-normal-curve', tag='AMIE 2026 Q4(a)', marks=7, topic='Tangent and normal',
 title='Tangent and normal to a curve where it cuts the x-axis: voice lesson with BUET-pattern solution',
 meta='Interactive graph lesson: find the tangent and normal to y(x-2)(x-3)-x+7=0 at the point where it cuts the x-axis, using implicit differentiation. Hear an English teacher and watch the BUET-style solution appear. Based on AMIE Mathematics-I 2026 Q4(a).',
 h1='Tangent and normal: the direction of travel and the direction of the axle',
 real='a wheel rolling along a curve. The <b>tangent</b> is the direction it travels; the <b>normal</b> is at right angles to it, along the wheel&rsquo;s axle.',
 hint='The curve blows up at the two dashed walls x = 2 and x = 3. Focus on the red point.', aria='Graph of the curve with its tangent and normal at the point seven, zero',
 card='Tangent and normal to a curve at the point where it cuts the x-axis',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 4(a)</div>","<u>Given:</u> the curve",eq("y(x &minus; 2)(x &minus; 3) &minus; x + 7 = 0",1),"<u>To find:</u> the equations of the tangent and normal at the point where it cuts the x-axis."],
["<u>Solution:</u> On the x-axis, y = 0. Putting y = 0 in (1): &minus;x + 7 = 0, so x = 7.",TH+" the point is <b>(7, 0)</b>."],
["Differentiating (1) with respect to x,",eq("y&prime;(x&minus;2)(x&minus;3) + y(2x &minus; 5) &minus; 1 = 0",2),"At (7, 0): &nbsp; y&prime;(5)(4) + 0 &minus; 1 = 0 &nbsp;"+IM+"&nbsp; y&prime; = 1/20","Slope of the tangent, m = 1/20."],
["<u>Tangent:</u> y &minus; 0 = "+f("1","20")+"(x &minus; 7)",eq("<b>x &minus; 20y &minus; 7 = 0</b>")],
["Slope of the normal = &minus;1/m = &minus;20.","<u>Normal:</u> y &minus; 0 = &minus;20(x &minus; 7)",eq("<b>20x + y &minus; 140 = 0</b>")],
["<div class='box'><b>Ans.</b> Tangent: x &minus; 20y &minus; 7 = 0. &nbsp; Normal: 20x + y &minus; 140 = 0.</div>"]];
const N=[
"Welcome. At any point of a curve, the tangent is the line that just touches it, showing the direction of travel. The normal is the line at right angles to it, like the axle direction of a wheel rolling on the curve. Here the curve has two vertical walls, at x equals two and three, where it blows up. We want the tangent and normal where it crosses the x axis.",
"Step one. The curve cuts the x axis where y is zero. Put y equals zero into the equation: minus x plus seven equals zero, so x is seven. The point is seven, zero.",
"Step two. Find the slope by differentiating the equation implicitly, treating y as a function of x. We get y prime times x minus two times x minus three, plus y times two x minus five, minus one, equals zero. At seven, zero, this gives twenty y prime minus one equals zero, so the slope is one twentieth.",
"Step three. The tangent passes through seven, zero with slope one twentieth: y equals x minus seven over twenty, or x minus twenty y minus seven equals zero. See how gently it leans.",
"Step four. The normal is at right angles, so its slope is minus the reciprocal, minus twenty. It passes through seven, zero: y equals minus twenty times x minus seven, or twenty x plus y minus one hundred forty equals zero. See how steeply it falls.",
"Step five. So the tangent is x minus twenty y minus seven equals zero, and the normal is twenty x plus y minus one hundred forty equals zero. The two lines cross at right angles at the point seven, zero."];
const T=["Welcome: direction and axle","Part 1: the point on the x-axis","Part 2: the slope","Part 3: the tangent","Part 4: the normal","Part 5: both equations"];''',
 draw=r'''win(-1,12,-1.5,1.5);frame();clipOn();
const Y=x=>(x-7)/((x-2)*(x-3));
ln2(2,-1.5,2,1.5,mute,1.5,true);ln2(3,-1.5,3,1.5,mute,1.5,true);
plot(Y,ink,3.5);
if(st>=3)plot(x=>(x-7)/20,wire,3.5,false,3,12);
if(st>=4)plot(x=>-20*(x-7),good,3.5,false,6.9,7.1);
c.restore();
if(st>=1)pt(7,0,red,false,"(7, 0)");
tx("walls at x = 2 and x = 3 (curve blows up)",14,26,mute,12);
if(st>=3)tx("tangent: slope 1/20",14,50,wire,13);if(st>=4)tx("normal: slope -20",14,74,good,13);
''')

# ---------------------------------------------------------------- Q4(b)
lesson(folder='astroid-pedal', tag='AMIE 2026 Q4(b)', marks=7, topic='Pedal equation',
 title='Pedal equation of the astroid (a sliding ladder): voice lesson with BUET-pattern solution',
 meta='Interactive graph lesson: the astroid x^(2/3)+y^(2/3)=a^(2/3) is the envelope of a sliding ladder; derive its pedal equation r^2 = a^2 - 3p^2 with live checks. Hear an English teacher and watch the BUET-style solution appear. Based on AMIE Mathematics-I 2026 Q4(b).',
 h1='A ladder slides down a wall: the pedal equation of the astroid',
 real='a ladder of length a sliding down a wall. Every position of the ladder is a tangent to the curve it sweeps out: the <b>astroid</b>. The <b>pedal equation</b> links r (corner to the point) with p (corner to the ladder).',
 hint='The orange segment is the ladder (the tangent). Green is p, the red dashed segment is r.', aria='Astroid curve with a sliding ladder as tangent and the distances p and r',
 card='Pedal equation of the astroid (the sliding ladder)',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 4(b)</div>","<u>Given:</u> the astroid x<sup>2/3</sup> + y<sup>2/3</sup> = a<sup>2/3</sup>.","<u>To find:</u> its pedal equation (the relation between p and r)."],
["<u>Solution:</u> The astroid can be written parametrically as",eq("x = a cos&sup3;t, &nbsp; y = a sin&sup3;t",1),"(check: x<sup>2/3</sup> + y<sup>2/3</sup> = a<sup>2/3</sup>(cos&sup2;t + sin&sup2;t) = a<sup>2/3</sup>)"],
["dx/dt = &minus;3a cos&sup2;t sin t, &nbsp; dy/dt = 3a sin&sup2;t cos t &nbsp;"+IM+"&nbsp; "+f("dy","dx")+" = &minus;tan t","Tangent at t: &nbsp; y &minus; a sin&sup3;t = &minus;tan t (x &minus; a cos&sup3;t)",eq("x sin t + y cos t = a sin t cos t",2)],
["p = perpendicular distance of the origin from the tangent (2),",eq("p = "+f("a sin t cos t","&radic;(sin&sup2;t + cos&sup2;t)")+" = a sin t cos t",3)],
["r&sup2; = x&sup2; + y&sup2; = a&sup2;(cos<sup>6</sup>t + sin<sup>6</sup>t)",eq("= a&sup2;(1 &minus; 3 sin&sup2;t cos&sup2;t)",4)],
["From (3), &nbsp; a&sup2; sin&sup2;t cos&sup2;t = p&sup2;. So (4) gives r&sup2; = a&sup2; &minus; 3p&sup2;.","<div class='box'><b>Ans.</b> The pedal equation is <b>r&sup2; = a&sup2; &minus; 3p&sup2;</b> (i.e. r&sup2; + 3p&sup2; = a&sup2;).</div>"]];
const N=[
"Welcome. A ladder leans against a wall and slides down. The curve traced out by all the positions of the ladder is called an astroid. Every position of the ladder is a tangent of the curve. The pedal equation links two distances: r, from the corner to the point on the curve, and p, from the corner to the tangent, which is the ladder. Watch the ladder slide.",
"Step one. Write the astroid with an angle t: x equals a cos cubed t, and y equals a sin cubed t. Check: x to the two thirds plus y to the two thirds is a to the two thirds times cos squared plus sin squared, which is a to the two thirds. Good.",
"Step two. The slope is dy by dx, which is minus tan t. So the tangent line is x sin t plus y cos t equals a sin t cos t. This line meets the axes at a cos t and a sin t, which are exactly the ends of a ladder of length a.",
"Step three. p is the distance from the origin to this tangent. For a line x sin t plus y cos t equals k, the distance is k over the square root of sin squared plus cos squared, which is just k. So p equals a sin t cos t. The green segment is p.",
"Step four. r is the distance from the origin to the point. Square it: r squared equals a squared times cos to the sixth plus sin to the sixth. And cos to the sixth plus sin to the sixth equals one minus three sin squared cos squared. The red dashed segment is r.",
"Step five. Now eliminate t. We know p squared equals a squared sin squared cos squared. So r squared equals a squared minus three p squared. That is the pedal equation. The number in the corner shows r squared plus three p squared always equals one, which is a squared with a equal to one."];
const T=["Welcome: the sliding ladder","Part 1: parametric form","Part 2: the tangent is the ladder","Part 3: p","Part 4: r","Part 5: eliminate t"];''',
 draw=r'''win(-1.84,1.84,-1.4,1.4);frame();clipOn();
c.strokeStyle=ink;c.lineWidth=3.5;c.beginPath();for(let i=0;i<=200;i++){const t=i/200*2*Math.PI,X=GX(Math.pow(Math.cos(t),3)),Y=GY(Math.pow(Math.sin(t),3));i?c.lineTo(X,Y):c.moveTo(X,Y)}c.closePath();c.stroke();
const t=Math.PI/2*(.5+.42*Math.sin(performance.now()/1500)),px=Math.pow(Math.cos(t),3),py=Math.pow(Math.sin(t),3),p=Math.sin(t)*Math.cos(t),r=Math.hypot(px,py);
if(st>=2)ln2(Math.cos(t),0,0,Math.sin(t),wire,3.5);
if(st>=3)ln2(0,0,p*Math.sin(t),p*Math.cos(t),good,3.5);
if(st>=4)ln2(0,0,px,py,red,3,true);
c.restore();
pt(px,py,ink,false);if(st>=3)pt(p*Math.sin(t),p*Math.cos(t),good,false);
tx("t = "+t.toFixed(2),14,26,ink,13);
if(st>=2)tx("ladder (tangent), length a = 1",14,48,wire,13);
if(st>=3)tx("p = "+p.toFixed(3),14,70,good,13);if(st>=4)tx("r = "+r.toFixed(3),14,92,red,13);
if(st>=5)tx("r^2 + 3p^2 = "+(r*r+3*p*p).toFixed(4)+"   (= a^2 = 1)",14,114,ink,13);
''')

# ---------------------------------------------------------------- Q4(c)
lesson(folder='asymptotes-cubic', tag='AMIE 2026 Q4(c)', marks=6, topic='Asymptotes',
 title='Asymptotes of a cubic curve: voice lesson with BUET-pattern solution',
 meta='Interactive graph lesson: find all asymptotes of x^3-3x^2y+4y^3-4xy+4y^2+x^2-x-y+7=0 using the highest-degree terms, including a repeated root. Hear an English teacher and watch the BUET-style solution appear. Based on AMIE Mathematics-I 2026 Q4(c).',
 h1='Where do the branches run off to? Asymptotes of a cubic curve',
 real='a road running towards the horizon: it gets closer and closer to a straight line without ever touching it. Engineers use asymptotes to see what a curve does for very large values.',
 hint='The black dots are the curve. The coloured lines appear as each asymptote is found.', aria='Cubic curve with its three asymptotes',
 card='Asymptotes of a cubic curve (including a repeated root)',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 4(c)</div>","<u>Given:</u> x&sup3; &minus; 3x&sup2;y + 4y&sup3; &minus; 4xy + 4y&sup2; + x&sup2; &minus; x &minus; y + 7 = 0.","<u>To find:</u> all asymptotes."],
["Put x = 1, y = m in the highest-degree terms:",eq("&phi;<sub>3</sub>(m) = 1 &minus; 3m + 4m&sup3; = (m + 1)(2m &minus; 1)&sup2; = 0",1),"&nbsp;"+IM+"&nbsp; m = &minus;1, &nbsp; 1/2, &nbsp; 1/2","Also &phi;<sub>2</sub>(m) = 1 &minus; 4m + 4m&sup2; = (1 &minus; 2m)&sup2;, &nbsp; &phi;<sub>1</sub>(m) = &minus;1 &minus; m."],
["<u>For the simple root m = &minus;1:</u> &nbsp; c = &minus;"+f("&phi;<sub>2</sub>(m)","&phi;<sub>3</sub>&prime;(m)"),"&phi;<sub>3</sub>&prime;(m) = 12m&sup2; &minus; 3 = 9, &nbsp; &phi;<sub>2</sub>(&minus;1) = 9 &nbsp;"+IM+"&nbsp; c = &minus;1","Asymptote: y = &minus;x &minus; 1, i.e. <b>x + y + 1 = 0</b>."],
["<u>For the double root m = 1/2:</u> &phi;<sub>3</sub>&prime;(1/2) = 0 and &phi;<sub>2</sub>(1/2) = 0, so we use",eq(f("c&sup2;","2!")+"&phi;<sub>3</sub>&Prime;(m) + c&phi;<sub>2</sub>&prime;(m) + &phi;<sub>1</sub>(m) = 0"),"&phi;<sub>3</sub>&Prime; = 24m = 12, &nbsp; &phi;<sub>2</sub>&prime; = &minus;4 + 8m = 0, &nbsp; &phi;<sub>1</sub>(1/2) = &minus;3/2",eq("6c&sup2; &minus; "+f("3","2")+" = 0 &nbsp;"+IM+"&nbsp; c = &plusmn; "+f("1","2"))],
["Asymptotes: &nbsp; y = "+f("x","2")+" + "+f("1","2")+" &nbsp; and &nbsp; y = "+f("x","2")+" &minus; "+f("1","2"),"i.e. &nbsp; <b>x &minus; 2y + 1 = 0</b> &nbsp; and &nbsp; <b>x &minus; 2y &minus; 1 = 0</b>."],
["Coefficients of x&sup3; and y&sup3; are non-zero, so there is no asymptote parallel to an axis.","<div class='box'><b>Ans.</b> x + y + 1 = 0, &nbsp; x &minus; 2y + 1 = 0, &nbsp; x &minus; 2y &minus; 1 = 0.</div>"]];
const N=[
"Welcome. An asymptote is a straight line that a curve approaches forever without touching, like a road running towards the horizon. This curve is a cubic, so it can have up to three. The black dots are the curve. Where do its branches run off to?",
"Step one. Look at the highest degree terms only, and put x equal to one, y equal to m. We get four m cubed, minus three m, plus one, equal to zero. This factors as m plus one times two m minus one all squared. So the slopes are m equals minus one, and m equals one half, twice.",
"Step two. For the simple slope m equals minus one, the intercept c equals minus phi two over phi three prime. Phi three prime at minus one is nine. Phi two at minus one is nine. So c is minus one, and the asymptote is x plus y plus one equals zero. Here it is.",
"Step three. For the repeated slope one half, phi three prime and phi two both vanish, so we need the second formula: c squared over two factorial times phi three double prime, plus c times phi two prime, plus phi one, equals zero. This gives six c squared minus three halves equals zero, so c equals plus or minus one half.",
"Step four. Two parallel asymptotes with slope one half: y equals x over two plus one half, and y equals x over two minus one half. In equation form, x minus two y plus one, and x minus two y minus one, each equal to zero. See the curve hugging them.",
"Step five. In total there are three asymptotes: x plus y plus one equals zero, x minus two y plus one equals zero, and x minus two y minus one equals zero. There is none parallel to the axes, because the x cubed and y cubed terms are present."];
const T=["Welcome: the horizon road","Part 1: highest-degree terms","Part 2: the simple root","Part 3: the double root","Part 4: two parallel asymptotes","Part 5: all three"];''',
 draw=r'''win(-7.9,7.9,-6,6);frame();
if(!window.IMP){const F=(x,y)=>x*x*x-3*x*x*y+4*y*y*y-4*x*y+4*y*y+x*x-x-y+7,pts=[],nx=220,ny=170,dx=15.8/nx,dy=12/ny;
 for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){const x=-7.9+i*dx,y=-6+j*dy,a=F(x,y),b=F(x+dx,y),d=F(x,y+dy);if(a*b<0)pts.push([x+dx*a/(a-b),y]);if(a*d<0)pts.push([x,y+dy*a/(a-d)])}window.IMP=pts}
clipOn();
if(st>=2)plot(x=>-x-1,wire,3,false);if(st>=4){plot(x=>(x+1)/2,good,3,false);plot(x=>(x-1)/2,red,3,false)}
c.fillStyle=ink;window.IMP.forEach(([x,y])=>c.fillRect(GX(x)-1.2,GY(y)-1.2,2.4,2.4));
c.restore();
tx("curve (black dots)",14,26,ink,13);
if(st>=2)tx("x + y + 1 = 0",14,48,wire,13);if(st>=4){tx("x - 2y + 1 = 0",14,70,good,13);tx("x - 2y - 1 = 0",14,92,red,13)}
''')

# ---------------------------------------------------------------- Q5(a)
lesson(folder='midpoints-quadrilateral', tag='AMIE 2026 Q5(a)', marks=7, topic='Vectors',
 title='Midpoints of a quadrilateral, proved by vectors: voice lesson with BUET-pattern solution',
 meta='Interactive lesson: prove by vectors that the lines joining midpoints of opposite sides of a quadrilateral and the line joining the midpoints of its diagonals are concurrent and bisect each other. Hear an English teacher and watch the BUET-style solution appear. Based on AMIE Mathematics-I 2026 Q5(a).',
 h1='Four pegs, one balance point: a vector proof about midpoints',
 real='a flat plate with four pegs at its corners. The point where all the midpoint lines meet is the <b>balance point</b> of the four corners (their average). The shape wobbles on screen, and the claim stays true.',
 hint='The quadrilateral keeps changing shape. The three coloured segments always cross at the same point G.', aria='Quadrilateral with midpoints of sides and diagonals meeting at one point',
 card='Four pegs, one balance point: the midpoints of a quadrilateral',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 5(a)</div>","<u>Given:</u> a quadrilateral ABCD. P, Q are the midpoints of AB, CD; R, S are the midpoints of BC, DA; M, N are the midpoints of the diagonals AC, BD.","<u>To prove:</u> PQ, RS and MN are concurrent and bisect each other."],
["<u>Proof:</u> Let the position vectors of A, B, C, D be <b>a, b, c, d</b>. Then",eq("<b>p</b> = "+f("a + b","2")+", &nbsp; <b>q</b> = "+f("c + d","2")+", &nbsp; <b>r</b> = "+f("b + c","2")+", &nbsp; <b>s</b> = "+f("d + a","2"),1)],
["Midpoint of PQ =",eq(f("<b>p</b> + <b>q</b>","2")+" = "+f("<b>a</b> + <b>b</b> + <b>c</b> + <b>d</b>","4"),2)],
["Midpoint of RS =",eq(f("<b>r</b> + <b>s</b>","2")+" = "+f("<b>a</b> + <b>b</b> + <b>c</b> + <b>d</b>","4"),3)],
["<b>m</b> = "+f("a + c","2")+", &nbsp; <b>n</b> = "+f("b + d","2")+". &nbsp; Midpoint of MN =",eq(f("<b>m</b> + <b>n</b>","2")+" = "+f("<b>a</b> + <b>b</b> + <b>c</b> + <b>d</b>","4"),4)],
["From (2), (3), (4) the three segments have the <b>same midpoint G</b>.",TH+" they pass through G (concurrent) and each is bisected at G.","<div class='box'>Proved. &nbsp; (G = (a + b + c + d)/4, the average of the four corners.)</div>"]];
const N=[
"Welcome. Imagine a flat plate with four pegs at its corners, A, B, C and D. Where is its balance point? We will show that three different pairs of midpoints all share one centre, which is that balance point, however the four corners are placed. Watch the shape wobble: the claim stays true.",
"Step one. Give each corner a position vector: a, b, c and d. The midpoints of the four sides are then the averages of their end points. P is a plus b over two, Q is c plus d over two, R is b plus c over two, and S is d plus a over two.",
"Step two. Join the midpoints of opposite sides, P to Q. Its own midpoint is the average of P and Q, which is a plus b plus c plus d, over four. Call this point G.",
"Step three. Do the same for the other pair, R to S. Its midpoint is also a plus b plus c plus d over four. The same point G.",
"Step four. Now the diagonals. The midpoint of A C is a plus c over two, and of B D is b plus d over two. The midpoint of the segment M N joining them is again a plus b plus c plus d over four. G once more.",
"Step five. All three segments share the same midpoint G, so they pass through one point, and each is cut in half there. They are concurrent and bisect each other. G is the average of the four corners, the balance point of the plate."];
const T=["Welcome: the balance point","Part 1: position vectors and midpoints","Part 2: midpoint of PQ","Part 3: midpoint of RS","Part 4: midpoint of MN","Part 5: they all meet at G"];''',
 draw=r'''win(-1.84,1.84,-1.4,1.4);frame();
const tm=performance.now(),wb=k=>.17*Math.sin(tm/1000+k),A=[-1.3+wb(0),-.8+wb(1)],B=[1.2+wb(2),-.9+wb(3)],C=[1+wb(4),.9+wb(5)],D=[-.9+wb(6),1+wb(7)];
const mid=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2],P=mid(A,B),R=mid(B,C),Q=mid(C,D),S=mid(D,A),M=mid(A,C),Nn=mid(B,D),G=[(A[0]+B[0]+C[0]+D[0])/4,(A[1]+B[1]+C[1]+D[1])/4];
const Ls=(a,b,col,w2,d)=>ln2(a[0],a[1],b[0],b[1],col,w2,d);
Ls(A,B,ink,3);Ls(B,C,ink,3);Ls(C,D,ink,3);Ls(D,A,ink,3);
if(st>=1)[[P,"P"],[Q,"Q"],[R,"R"],[S,"S"]].forEach(([p,l])=>pt(p[0],p[1],mute,false,l));
if(st>=2)Ls(P,Q,wire,3.5);if(st>=3)Ls(R,S,good,3.5);
if(st>=4){Ls(A,C,mute,2,true);Ls(B,D,mute,2,true);Ls(M,Nn,red,3.5);pt(M[0],M[1],red,false,"M");pt(Nn[0],Nn[1],red,false,"N")}
[[A,"A"],[B,"B"],[C,"C"],[D,"D"]].forEach(([p,l])=>pt(p[0],p[1],ink,false,l));
if(st>=2)pt(G[0],G[1],st>=5?red:wire,false,st>=5?"G (common midpoint)":"");
tx("G = (a + b + c + d)/4",14,26,st>=2?red:mute,14);
''')

# ---------------------------------------------------------------- Q5(b)
lesson(folder='orthonormal-vectors', tag='AMIE 2026 Q5(b)', marks=7, topic='Vectors',
 title='Orthogonal unit vectors (a tilted set of axes): voice lesson with BUET-pattern solution',
 meta='Interactive 3D lesson: verify that u=(2i-2j+k)/3, v=(i+2j+2k)/3, w=(2i+j-2k)/3 are mutually orthogonal unit vectors, like the tilted axes of a drone. Hear an English teacher and watch the BUET-style solution appear. Based on AMIE Mathematics-I 2026 Q5(b).',
 h1='Are these a tilted set of axes? Orthogonal unit vectors',
 real='the three axes of a camera or a drone. Even when it is tilted, they stay at <b>right angles</b> to each other and each has <b>length one</b>. The dot product tests the angles; the length formula tests the size.',
 hint='Drag the picture to rotate it. Dashed grey arrows are the ordinary axes i, j, k.', aria='Three perpendicular unit vectors forming a tilted frame in 3D',
 card='Orthogonal unit vectors: a tilted set of axes (3D)',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 5(b)</div>","<u>Given:</u> <b>u</b> = (2<b>i</b> &minus; 2<b>j</b> + <b>k</b>)/3, &nbsp; <b>v</b> = (<b>i</b> + 2<b>j</b> + 2<b>k</b>)/3, &nbsp; <b>w</b> = (2<b>i</b> + <b>j</b> &minus; 2<b>k</b>)/3.","<u>To verify:</u> they are mutually orthogonal unit vectors."],
["<u>Unit vectors:</u>",eq("|<b>u</b>| = "+f("&radic;(4 + 4 + 1)","3")+" = 1, &nbsp; |<b>v</b>| = "+f("&radic;(1 + 4 + 4)","3")+" = 1, &nbsp; |<b>w</b>| = "+f("&radic;(4 + 1 + 4)","3")+" = 1"),"So each of u, v, w is a unit vector."],
["<u>Orthogonality:</u>",eq("<b>u</b> &middot; <b>v</b> = "+f("(2)(1) + (&minus;2)(2) + (1)(2)","9")+" = "+f("2 &minus; 4 + 2","9")+" = 0")],
[eq("<b>v</b> &middot; <b>w</b> = "+f("(1)(2) + (2)(1) + (2)(&minus;2)","9")+" = "+f("2 + 2 &minus; 4","9")+" = 0")],
[eq("<b>w</b> &middot; <b>u</b> = "+f("(2)(2) + (1)(&minus;2) + (&minus;2)(1)","9")+" = "+f("4 &minus; 2 &minus; 2","9")+" = 0")],
["<div class='box'><b>Ans.</b> |u| = |v| = |w| = 1 and u&middot;v = v&middot;w = w&middot;u = 0. Hence u, v, w are mutually orthogonal unit vectors.</div>"]];
const N=[
"Welcome. Think of the three axes of a camera or a drone. They must be at right angles to each other, and each of length one, even when the drone is tilted. Here are three vectors u, v and w. Are they such a tilted set of axes? Drag the picture and look. We will test lengths first, then angles.",
"Step one. Length. For u, the square root of four plus four plus one, over three, is three over three, which is one. For v, one plus four plus four is nine, so also one. For w, four plus one plus four is nine, again one. All three are unit vectors.",
"Step two. Right angles are tested with the dot product: zero means perpendicular. For u and v: two times one, minus two times two, plus one times two, is two minus four plus two, which is zero, over nine. Perpendicular.",
"Step three. For v and w: one times two, plus two times one, plus two times minus two, is two plus two minus four, which is zero. Perpendicular.",
"Step four. For w and u: two times two, plus one times minus two, plus minus two times one, is four minus two minus two, which is zero. Perpendicular again.",
"Step five. All three vectors have length one and every pair is at right angles. So they are mutually orthogonal unit vectors: a tilted set of axes, exactly like the frame of a rotated drone."];
const T=["Welcome: a tilted frame","Part 1: lengths","Part 2: u and v","Part 3: v and w","Part 4: w and u","Part 5: conclusion"];''',
 draw=GRID3 + r'''const U=[2/3,-2/3,1/3],V=[1/3,2/3,2/3],Wv=[2/3,1/3,-2/3],k=3.2,hl=a=>a.includes(st)?5.5:3;
[["i",[1,0,0]],["j",[0,1,0]],["k",[0,0,1]]].forEach(([l,p])=>arrow(O,sc(p,k),mute,1.2,true,l));
arrow(O,sc(U,k),wire,hl([2,4]),false,"u");arrow(O,sc(V,k),good,hl([2,3]),false,"v");arrow(O,sc(Wv,k),red,hl([3,4]),false,"w");
c.font="14px ui-monospace,Menlo,monospace";c.fillStyle=ink;
if(st>=1)c.fillText("|u| = |v| = |w| = 1",14,26);
if(st>=2)c.fillText("u.v = "+dt(U,V).toFixed(3),14,50);if(st>=3)c.fillText("v.w = "+dt(V,Wv).toFixed(3),14,74);if(st>=4)c.fillText("w.u = "+dt(Wv,U).toFixed(3),14,98);
''' + ROT)

# ---------------------------------------------------------------- Q6(a)
lesson(folder='triple-product', tag='AMIE 2026 Q6(a)', marks=7, topic='Vectors',
 title='Vector triple product expanded in u, v, w: voice lesson with BUET-pattern solution',
 meta='Interactive 3D lesson: expand (u x v) x w for u=(2t,1,-t^2), v=(1,-2,2), w=(3,0,4) as a combination of u, v and w, with a live numeric check. Hear an English teacher and watch the BUET-style solution appear. Based on AMIE Mathematics-I 2026 Q6(a).',
 h1='The vector triple product: a cross of a cross, rewritten with two dot products',
 real='spinning bodies. When an object changes its spin axis, a <b>cross product of a cross product</b> appears. The identity &ldquo;back-cab&rdquo; rewrites it using only two dot products, which are much easier to compute.',
 hint='Drag to rotate. The parameter t changes on its own; the numbers in the corner compare the direct result with the formula.', aria='Three vectors, their cross product and the triple product in 3D',
 card='The vector triple product (a cross of a cross), expanded',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 6(a)</div>","<u>Given:</u> <b>u</b> = 2t<b>i</b> + <b>j</b> &minus; t&sup2;<b>k</b>, &nbsp; <b>v</b> = <b>i</b> &minus; 2<b>j</b> + 2<b>k</b>, &nbsp; <b>w</b> = 3<b>i</b> + 4<b>k</b>.","<u>To find:</u> <b>M</b>(t) = (<b>u</b> &times; <b>v</b>) &times; <b>w</b> in the form a(t)<b>u</b> + b(t)<b>v</b> + c(t)<b>w</b>."],
["<u>Solution:</u> For any vectors <b>A, B, C</b>,",eq("(<b>A</b> &times; <b>B</b>) &times; <b>C</b> = (<b>A</b> &middot; <b>C</b>) <b>B</b> &minus; (<b>B</b> &middot; <b>C</b>) <b>A</b>",1),"Here A = u, B = v, C = w."],
["<b>u</b> &middot; <b>w</b> = (2t)(3) + (1)(0) + (&minus;t&sup2;)(4) = 6t &minus; 4t&sup2;","<b>v</b> &middot; <b>w</b> = (1)(3) + (&minus;2)(0) + (2)(4) = 11"],
["From (1),",eq("<b>M</b> = (<b>u</b> &middot; <b>w</b>) <b>v</b> &minus; (<b>v</b> &middot; <b>w</b>) <b>u</b> = (6t &minus; 4t&sup2;) <b>v</b> &minus; 11 <b>u</b>",2)],
["Comparing with a(t)<b>u</b> + b(t)<b>v</b> + c(t)<b>w</b>:","<div class='box'><b>Ans.</b> &nbsp; a(t) = &minus;11, &nbsp; b(t) = 6t &minus; 4t&sup2;, &nbsp; c(t) = 0.</div>"],
["<u>Check (t = 1):</u> u = (2, 1, &minus;1), v = (1, &minus;2, 2), w = (3, 0, 4). u &times; v = (0, &minus;5, &minus;5); &nbsp; (u &times; v) &times; w = (&minus;20, &minus;15, 15).","Formula: &minus;11u + 2v = (&minus;22 + 2, &minus;11 &minus; 4, 11 + 4) = (&minus;20, &minus;15, 15) &nbsp; &#10003;"]];
const N=[
"Welcome. When a spinning object changes direction, expressions appear that involve a cross product of a cross product. Such an expression is called a vector triple product. It looks complicated, but it can always be written using just two of its ingredients. Here u changes with a parameter t. Watch the arrows move, with red the final result.",
"Step one. We have three vectors: u, which depends on t, v, and w. The red arrow will be u cross v, then crossed with w. Notice that u cross v stands at right angles to both u and v.",
"Step two. The rule for a triple product: A cross B, crossed with C, equals A dot C times B, minus B dot C times A. It is often remembered as back, cab, minus, back, cab. The grey arrow is u cross v.",
"Step three. We need two dot products. u dot w is two t times three, plus minus t squared times four, which is six t minus four t squared. v dot w is three plus eight, which is eleven. And w has no j component, so the middle number of v does not matter.",
"Step four. Put them in. M equals six t minus four t squared times v, minus eleven times u, with nothing of w. So a of t is minus eleven, b of t is six t minus four t squared, and c of t is zero. The red arrow is built from the two dashed arrows.",
"Step five. Check with t equal to one. Direct calculation gives u cross v equals zero, minus five, minus five, and crossing with w gives minus twenty, minus fifteen, fifteen. The formula gives minus eleven u plus two v, which is the same. The numbers in the corner agree."];
const T=["Welcome: a cross of a cross","Part 1: the three vectors","Part 2: back-cab rule","Part 3: two dot products","Part 4: assemble","Part 5: check with t = 1"];''',
 draw=GRID3 + r'''const t=st>=5?1:1+.8*Math.sin(performance.now()/1400),u=[2*t,1,-t*t],v=[1,-2,2],w=[3,0,4],uv=cr(u,v),Mv=cr(uv,w),a=-11,b=6*t-4*t*t;
arrow(O,u,wire,3.5,false,"u");arrow(O,v,good,3.5,false,"v");arrow(O,w,ink,3.5,false,"w");
if(st>=2)arrow(O,sc(uv,.3),mute,3,true,"u x v");
if(st>=1)arrow(O,sc(Mv,.15),red,5,false,"M");
if(st>=4){arrow(O,sc(u,a*.15),wire,2.5,true);arrow(sc(u,a*.15),sc(Mv,.15),good,2.5,true)}
c.font="13px ui-monospace,Menlo,monospace";c.fillStyle=ink;c.fillText("t = "+t.toFixed(2),14,26);
if(st>=1)c.fillText("direct (uxv)xw = ("+Mv.map(x=>x.toFixed(1)).join(", ")+")",14,50);
if(st>=4){const F2=ad(sc(u,a),sc(v,b));c.fillText("-11u + b v      = ("+F2.map(x=>x.toFixed(1)).join(", ")+")",14,74);c.fillText("b = 6t - 4t^2 = "+b.toFixed(2),14,98)}
''' + ROT)

# ---------------------------------------------------------------- Q7(a)
lesson(folder='point-line-distance', tag='AMIE 2026 Q7(a)', marks=7, topic='3D geometry',
 title='Distance of a point from a line in 3D: voice lesson with BUET-pattern solution',
 meta='Interactive 3D lesson: find the distance of the point (-2,3,4) from the line through (-1,3,2) with direction ratios 12, 3, -4, using the cross product (parallelogram area). Hear an English teacher and watch the BUET-style solution appear. Based on AMIE Mathematics-I 2026 Q7(a).',
 h1='How far is a drone from a cable? Distance of a point from a line',
 real='a drone hovering near a straight power cable. The shortest distance is measured at a right angle to the cable. The <b>cross product</b> gives the area of a parallelogram; area divided by the base is the height, i.e. the distance.',
 hint='Drag to rotate. The red segment is the shortest distance; its end on the cable is the foot of the perpendicular.', aria='A point, a straight line and the perpendicular distance between them in 3D',
 card='Distance of a point from a line (a drone and a cable, 3D)',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 7(a)</div>","<u>Given:</u> the point P(&minus;2, 3, 4) and a line through A(&minus;1, 3, 2) whose direction ratios are 12, 3, &minus;4.","<u>To find:</u> the distance of P from the line."],
["<u>Solution:</u> Direction of the line: <b>d</b> = 12<b>i</b> + 3<b>j</b> &minus; 4<b>k</b>,",eq("|<b>d</b>| = &radic;(144 + 9 + 16) = 13",1)],
["Vector from A to P,",eq("<b>AP</b> = (&minus;2 + 1)<b>i</b> + (3 &minus; 3)<b>j</b> + (4 &minus; 2)<b>k</b> = &minus;<b>i</b> + 2<b>k</b>",2)],
["<b>AP</b> &times; <b>d</b> =",eq(det(["&minus;1","0","2"],["12","3","&minus;4"])),eq("= <b>i</b>(0 &minus; 6) &minus; <b>j</b>(4 &minus; 24) + <b>k</b>(&minus;3 &minus; 0) = &minus;6<b>i</b> + 20<b>j</b> &minus; 3<b>k</b>",3),eq("|<b>AP</b> &times; <b>d</b>| = &radic;(36 + 400 + 9) = &radic;445")],
["The area of the parallelogram on AP and d = |AP &times; d| = base &times; height, with base |d| = 13. So",eq("distance = "+f("|<b>AP</b> &times; <b>d</b>|","|<b>d</b>|")+" = <b>"+f("&radic;445","13")+"</b> &asymp; 1.62",4)],
["<u>Check:</u> AP &middot; d = &minus;12 + 0 &minus; 8 = &minus;20. &nbsp; distance&sup2; = |AP|&sup2; &minus; "+f("(AP&middot;d)&sup2;","|d|&sup2;")+" = 5 &minus; "+f("400","169")+" = "+f("445","169")+" &nbsp; &#10003;","<div class='box'><b>Ans.</b> The distance is &radic;445 / 13 &asymp; 1.62 units.</div>"]];
const N=[
"Welcome. A drone flies at a point P, and a straight cable runs through the air along a line. How far is the drone from the cable? The distance we want is the shortest one, measured at a right angle to the line. Drag the picture to look from different sides.",
"Step one. The line passes through A, and its direction is twelve, three, minus four. The length of this direction is the square root of one hundred forty four plus nine plus sixteen, which is thirteen. The drone is at P.",
"Step two. Draw the vector from A to P. It is P minus A: minus one, zero, two. This arrow is slanted, so its length is not yet the answer.",
"Step three. The cross product of A P with the direction d is the area of the parallelogram they make. It works out to minus six, twenty, minus three. Its length is the square root of thirty six plus four hundred plus nine, which is root four hundred forty five.",
"Step four. A parallelogram's area is base times height. The base is the length of d, which is thirteen, so the height is root four hundred forty five over thirteen. That height is exactly the shortest distance, about one point six two. The red segment shows it.",
"Step five. A second check, using projection. A P dot d is minus twelve minus eight, which is minus twenty. The square of the distance is the length of A P squared, five, minus twenty squared over thirteen squared, which is four hundred forty five over one hundred sixty nine. The same answer. The red dot is the foot of the perpendicular."];
const T=["Welcome: a drone and a cable","Part 1: the line and the point","Part 2: the vector AP","Part 3: the cross product","Part 4: height of the parallelogram","Part 5: check by projection"];''',
 draw=GRID3 + r'''const c0=[-1.5,3,3],Rl=p=>sc(ad(p,sc(c0,-1)),1.9),A=[-1,3,2],Pp=[-2,3,4],d=[12,3,-4],dh=sc(d,1/13),AP=[-1,0,2],s=dt(AP,dh),Ft=ad(A,sc(dh,s)),cx=cr(AP,d);
seg(Rl(ad(A,sc(dh,-6))),Rl(ad(A,sc(dh,6))),ink,4,false);
dot(Rl(A),ink,"A");dot(Rl(Pp),red,"P");
if(st>=2)arrow(Rl(A),Rl(Pp),mute,3,true,"AP");
if(st>=3)arrow(Rl(A),ad(Rl(A),sc(cx,.25)),wire,4,false,"AP x d");
if(st>=4){seg(Rl(Pp),Rl(Ft),red,5,false);dot(Rl(Ft),red,"foot")}
c.font="13px ui-monospace,Menlo,monospace";c.fillStyle=ink;
if(st>=3)c.fillText("|AP x d| = "+Math.hypot(...cx).toFixed(2),14,26);
if(st>=4)c.fillText("distance = |AP x d|/|d| = "+(Math.hypot(...cx)/13).toFixed(3),14,50);
''' + ROT)

# ---------------------------------------------------------------- Q7(c)
lesson(folder='skew-lines-planes', tag='AMIE 2026 Q7(c)', marks=6, topic='3D geometry',
 title='Shortest distance between a line and a line given by two planes: voice lesson with BUET-pattern solution',
 meta='Interactive 3D lesson: shortest distance and its equations between the line x/4=(y+1)/3=(z-2)/2 and the line of intersection of the planes 5x-2y-3z+6=0 and x-3y+2z-3=0. Hear an English teacher and watch the BUET-style solution appear. Based on AMIE Mathematics-I 2026 Q7(c).',
 h1='Two pipes, one given by two walls: shortest distance and its equations',
 real='two pipes that never touch. One is described directly; the other is the crease where two walls meet. The <b>common perpendicular</b> gives the closest approach, and two planes describe the line along which it is measured.',
 hint='Drag to rotate. The red segment is the closest approach; the dashed red line is the line of shortest distance.', aria='Two skew lines in 3D with the common perpendicular between them',
 card='Shortest distance and its equations (line and a line of two planes, 3D)',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 7(c)</div>","<u>Given:</u> &nbsp; L<sub>1</sub>: "+f("x","4")+" = "+f("y+1","3")+" = "+f("z&minus;2","2")+" &nbsp; and &nbsp; L<sub>2</sub>: 5x &minus; 2y &minus; 3z + 6 = 0 = x &minus; 3y + 2z &minus; 3.","<u>To find:</u> the magnitude and the equations of the shortest distance."],
["L<sub>1</sub> passes through P<sub>1</sub>(0, &minus;1, 2) with direction <b>d</b><sub>1</sub> = 4<b>i</b> + 3<b>j</b> + 2<b>k</b>.","For L<sub>2</sub>: &nbsp; <b>d</b><sub>2</sub> = (5, &minus;2, &minus;3) &times; (1, &minus;3, 2) = &minus;13(<b>i</b> + <b>j</b> + <b>k</b>); &nbsp; take <b>d</b><sub>2</sub> = <b>i</b> + <b>j</b> + <b>k</b>.","Putting x = 0: &minus;2y &minus; 3z + 6 = 0 and &minus;3y + 2z &minus; 3 = 0 give y = 3/13, z = 24/13. So P<sub>2</sub>(0, 3/13, 24/13) lies on L<sub>2</sub>."],
["Common perpendicular direction,",eq("<b>n</b> = <b>d</b><sub>1</sub> &times; <b>d</b><sub>2</sub> = "+det(["4","3","2"],["1","1","1"])+" = <b>i</b> &minus; 2<b>j</b> + <b>k</b>",1),"|<b>n</b>| = &radic;6."],
["<b>P<sub>1</sub>P<sub>2</sub></b> = 0<b>i</b> + "+f("16","13")+"<b>j</b> &minus; "+f("2","13")+"<b>k</b>, &nbsp; <b>P<sub>1</sub>P<sub>2</sub></b> &middot; <b>n</b> = &minus;"+f("32","13")+" &minus; "+f("2","13")+" = &minus;"+f("34","13"),"Shortest distance = "+f("|<b>P<sub>1</sub>P<sub>2</sub></b> &middot; <b>n</b>|","|<b>n</b>|")+" = <b>"+f("34","13&radic;6")+"</b> &asymp; 1.07"],
["<u>Equations of the shortest distance.</u> Plane through L<sub>1</sub> containing <b>n</b>: normal = <b>d</b><sub>1</sub> &times; <b>n</b> = 7<b>i</b> &minus; 2<b>j</b> &minus; 11<b>k</b>,",eq("7x &minus; 2(y + 1) &minus; 11(z &minus; 2) = 0 &nbsp;"+IM+"&nbsp; 7x &minus; 2y &minus; 11z + 20 = 0",2),"Plane through L<sub>2</sub> containing <b>n</b>: normal = <b>d</b><sub>2</sub> &times; <b>n</b> = 3<b>i</b> &minus; 3<b>k</b> &prop; <b>i</b> &minus; <b>k</b>,",eq("x &minus; (z &minus; 24/13) = 0 &nbsp;"+IM+"&nbsp; 13x &minus; 13z + 24 = 0",3)],
["<div class='box'><b>Ans.</b> Shortest distance = 34/(13&radic;6) &asymp; 1.07. &nbsp; Its equations: &nbsp; 7x &minus; 2y &minus; 11z + 20 = 0 = 13x &minus; 13z + 24 = 0.</div>"]];
const N=[
"Welcome. Two straight pipes run through a building and never meet. The first is given by a point and a direction. The second is where two flat walls cross each other. We want the shortest gap between them, and the straight line along which that gap is measured. Drag the picture to look from every side.",
"Step one. The first line passes through the point zero, minus one, two, with direction four, three, two. For the second line we only have two planes. A line where two planes meet has a direction at right angles to both of their normals, so take the cross product of the normals. It gives minus thirteen times one, one, one. So the direction is one, one, one. A point on it: put x equal to zero, and solve to get y equals three over thirteen, z equals twenty four over thirteen.",
"Step two. The shortest gap runs along the common perpendicular, whose direction is the cross product of the two line directions. Four, three, two crossed with one, one, one gives one, minus two, one. Its length is root six. The red arrow n stands at right angles to both lines.",
"Step three. Join the two chosen points. Its dot product with n is minus thirty four over thirteen. The shortest distance is the size of this over the length of n: thirty four over thirteen root six, about one point zero seven. The red segment shows this gap.",
"Step four. For the equations of the shortest distance line, we need two planes that both contain it. One plane contains the first line and the direction n, giving seven x minus two y minus eleven z plus twenty equals zero. The other contains the second line and n, giving thirteen x minus thirteen z plus twenty four equals zero. The dashed red line is where they meet.",
"Step five. So the shortest distance is thirty four over thirteen root six, which is about one point zero seven. Its equations are seven x minus two y minus eleven z plus twenty equals zero, and thirteen x minus thirteen z plus twenty four equals zero."];
const T=["Welcome: two pipes","Part 1: a point and a direction for each","Part 2: the common perpendicular","Part 3: the distance","Part 4: equations of the shortest line","Part 5: the answer"];''',
 draw=GRID3 + r'''const c0=[.09,-.33,1.94],Rl=p=>sc(ad(p,sc(c0,-1)),2.2),P1=[0,-1,2],P2=[0,3/13,24/13],d1=[4,3,2],d2=[1,1,1],nh=nrm([1,-2,1]),C1=ad(P1,sc(d1,1/13)),C2=ad(P2,sc(d2,-5/39));
seg(Rl(ad(P1,sc(d1,-.35))),Rl(ad(P1,sc(d1,.5))),wire,st==1?6:4,false);seg(Rl(ad(P2,sc(d2,-1.2))),Rl(ad(P2,sc(d2,1.2))),good,st==1?6:4,false);
let q=pr(Rl(ad(P1,sc(d1,.5))));c.fillStyle=wire;c.font="bold 14px system-ui";c.fillText("line L1",q[0]+6,q[1]);q=pr(Rl(ad(P2,sc(d2,1.2))));c.fillStyle=good;c.fillText("line L2 (two walls meet)",q[0]-40,q[1]-8);
if(st>=1){dot(Rl(P1),wire,"P1");dot(Rl(P2),good,"P2")}
if(st>=2)arrow(Rl(C1),ad(Rl(C1),sc(nh,2.4)),red,st==2?5:2.5,false,"n");
if(st>=3){seg(Rl(C1),Rl(C2),red,6,false);dot(Rl(C1),red,"");dot(Rl(C2),red,"")}
if(st>=4)seg(Rl(ad(C1,sc(nh,-1.3))),Rl(ad(C1,sc(nh,1.3))),red,2,true);
c.font="13px ui-monospace,Menlo,monospace";c.fillStyle=ink;
if(st>=3)c.fillText("shortest distance = 34/(13*sqrt6) = 1.068",14,26);
''' + ROT)


# ---------------------------------------------------------------- Q5(c)
# Reading used: a=2i+j-k, b=i+j+2k (note a+b=c), "unit vector coplanar with a and b and perpendicular to c".
lesson(folder='coplanar-unit-vector', tag='AMIE 2026 Q5(c)', marks=6, topic='Vectors',
 title='A unit vector in a plane and perpendicular to a given vector: voice lesson with BUET-pattern solution',
 meta='Interactive 3D lesson: find the unit vector coplanar with a=2i+j-k and b=i+j+2k and perpendicular to c=3i+2j+k (c = a + b), like a direction on a sloping roof. Hear an English teacher and watch the BUET-style solution appear. Based on AMIE Mathematics-I 2026 Q5(c).',
 h1='A direction that stays on the roof and cuts across a rafter at a right angle',
 real='a sloping roof. Three rafters a, b and c all lie in the flat roof. A direction that is <b>coplanar</b> with them stays on the roof; making it <b>perpendicular</b> to c makes it cut across the rafter c at a right angle.',
 hint='Drag to rotate. The see-through sheet is the plane containing a, b and c. Reading used: coplanar with a and b, perpendicular to c (note c = a + b).', aria='Three vectors in a plane and a unit vector in that plane perpendicular to one of them',
 card='A unit vector in a plane and perpendicular to a given vector (3D)',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 5(c)</div>","<u>Given:</u> <b>a</b> = 2<b>i</b> + <b>j</b> &minus; <b>k</b>, &nbsp; <b>b</b> = <b>i</b> + <b>j</b> + 2<b>k</b>, &nbsp; <b>c</b> = 3<b>i</b> + 2<b>j</b> + <b>k</b>.","<u>To find:</u> a unit vector coplanar with <b>a</b> and <b>b</b> and perpendicular to <b>c</b>."],
["<u>Solution:</u> Here",eq("<b>a</b> + <b>b</b> = (2+1)<b>i</b> + (1+1)<b>j</b> + (&minus;1+2)<b>k</b> = 3<b>i</b> + 2<b>j</b> + <b>k</b> = <b>c</b>",1),"so <b>a, b, c</b> all lie in one plane."],
["Any vector <b>r</b> in this plane is",eq("<b>r</b> = &lambda;<b>a</b> + &mu;<b>b</b> = (2&lambda; + &mu;)<b>i</b> + (&lambda; + &mu;)<b>j</b> + (&minus;&lambda; + 2&mu;)<b>k</b>",2)],
["<b>r</b> is perpendicular to <b>c</b>, so <b>r</b> &middot; <b>c</b> = 0:",eq("3(2&lambda; + &mu;) + 2(&lambda; + &mu;) + (&minus;&lambda; + 2&mu;) = 0"),eq("7&lambda; + 7&mu; = 0 &nbsp;"+IM+"&nbsp; &mu; = &minus;&lambda;",3),"Putting in (2): &nbsp; <b>r</b> = &lambda;(<b>a</b> &minus; <b>b</b>) = &lambda;(<b>i</b> &minus; 3<b>k</b>)"],
["|<b>i</b> &minus; 3<b>k</b>| = &radic;(1 + 9) = &radic;10. So the unit vector is",eq("<b>&circ;r</b> = &plusmn; "+f("<b>i</b> &minus; 3<b>k</b>","&radic;10"),4),"<div class='box'><b>Ans.</b> &nbsp; &plusmn;(<b>i</b> &minus; 3<b>k</b>)/&radic;10</div>"],
["<u>Check:</u> (i &minus; 3k) &middot; c = 3 &minus; 3 = 0 &nbsp; &#10003; &nbsp; Normal of the plane: <b>a</b> &times; <b>b</b> = 3<b>i</b> &minus; 5<b>j</b> + <b>k</b>, and (i &minus; 3k) &middot; (3i &minus; 5j + k) = 3 &minus; 3 = 0, so it lies in the plane &nbsp; &#10003;"]];
const N=[
"Welcome. Picture a sloping roof. Three rafters lie flat in the roof, along three directions a, b and c. We want a direction that stays on the roof, so it is coplanar with them, and also cuts across the rafter c at a right angle. Drag the picture to look from every side.",
"Step one. Add a and b: two plus one, one plus one, minus one plus two, which is three, two, one. That is exactly c. So c is just the sum of a and b, and all three arrows lie in one flat sheet, the roof.",
"Step two. Any direction on the roof can be built from a and b: take lambda of a plus mu of b. Written out, its three components are two lambda plus mu, lambda plus mu, and minus lambda plus two mu.",
"Step three. We need it at right angles to c, so its dot product with c must be zero. Three times two lambda plus mu, plus two times lambda plus mu, plus minus lambda plus two mu, simplifies to seven lambda plus seven mu. Setting it to zero gives mu equals minus lambda. So the direction is a minus b, which is i minus three k.",
"Step four. Make its length one. The length of i minus three k is root ten. So the unit vector is i minus three k over root ten, or its opposite.",
"Step five. Check. Its dot product with c is three minus three, zero. And with the normal of the roof, a cross b, which is three, minus five, one, it is also zero, so it truly lies on the roof. The red arrow is our answer."];
const T=["Welcome: a direction on the roof","Part 1: c is a plus b","Part 2: any direction in the plane","Part 3: perpendicular to c","Part 4: make it a unit vector","Part 5: check"];''',
 draw=GRID3 + r'''const a=[2,1,-1],b=[1,1,2],cc=[3,2,1],rr=nrm([1,0,-3]),nn=cr(a,b),k=1.2;
function patchf(nv,half,col,al){const n0=nrm(nv),hp=Math.abs(n0[0])<.9?[1,0,0]:[0,1,0],u=nrm(cr(n0,hp)),v=nrm(cr(n0,u));const cs=[[1,1],[1,-1],[-1,-1],[-1,1]].map(([x,y])=>pr(ad(sc(u,x*half),sc(v,y*half))));c.beginPath();cs.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.closePath();c.globalAlpha=al;c.fillStyle=col;c.fill();c.globalAlpha=1;c.strokeStyle=col;c.lineWidth=2;c.stroke()}
if(st>=1)patchf(nn,4.4,wire,.16);
arrow(O,sc(a,k),wire,3.5,false,"a");arrow(O,sc(b,k),good,3.5,false,"b");arrow(O,sc(cc,k),ink,3.5,false,"c = a + b");
if(st>=1){arrow(sc(a,k),sc(cc,k),good,1.8,true);arrow(sc(b,k),sc(cc,k),wire,1.8,true)}
if(st>=3)arrow(O,sc(rr,3.2),red,st>=4?6:5,false,"required unit direction");
if(st>=5)arrow(O,sc(nrm(nn),2.6),mute,2,true,"normal of the roof");
c.font="13px ui-monospace,Menlo,monospace";c.fillStyle=ink;
if(st>=1)c.fillText("a + b = ("+ad(a,b).join(", ")+") = c",14,26);
if(st>=3)c.fillText("r.c = "+dt(rr,cc).toFixed(3),14,50);
if(st>=4)c.fillText("|r| = "+Math.hypot(...rr).toFixed(3),14,74);
''' + ROT)

# ================================================================ assemble
def build(k):
    s = TPL
    s = s.replace('{{TITLE}}', k['title']).replace('{{META}}', k['meta'].replace('"', "'"))
    s = s.replace('{{TAGMARKS}}', '%s &middot; %d marks' % (k['tag'], k['marks']))
    s = s.replace('{{TOPLINE}}', 'Mathematics-I &middot; %s &middot; %s' % (k['topic'], k['tag']))
    s = s.replace('{{H1}}', k['h1']).replace('{{REAL}}', k['real']).replace('{{HINT}}', k['hint']).replace('{{ARIA}}', k['aria'])
    s = s.replace('{{DATA}}', k['data']).replace('{{DRAW}}', 'function draw(){' + HEAD + k['draw'] + '}\n')
    assert '{{' not in s, k['folder']
    d = os.path.join(ROOT, 'lessons', 'math1', k['folder'])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'lesson.html'), 'w').write(s)

for k in L:
    build(k)

# index cards
idx_path = os.path.join(ROOT, 'index.html')
idx = open(idx_path).read()
for k in L:
    href = 'lessons/math1/%s/lesson.html' % k['folder']
    if href in idx:
        continue
    card = '<a class="lesson" href="%s"><b>%s</b><div class="tag">%s &middot; %d marks &middot; voice lesson</div></a>\n' % (href, k['card'], k['tag'], k['marks'])
    idx = idx.replace('<p class="tag">More lessons', card + '<p class="tag">More lessons')
open(idx_path, 'w').write(idx)
print(len(L), 'lessons built')
json.dump([k['folder'] for k in L], open(os.path.join(ROOT, 'tools', 'built_2026.json'), 'w'))
