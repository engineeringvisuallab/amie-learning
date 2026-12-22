# Math-I Oct 2022, batch 1: Q1(a) to Q3(b). Reuses build_apr2023_b2.py, relabelled for Oct 2022.
# Run from repo root:  python3 tools/build_oct2022_b1.py
src = open('tools/build_apr2023_b2.py', encoding='utf-8').read()
head, tail = src[:src.index("lesson(folder=")], src[src.index("def q(s): return"):]
head = head.replace("['math1']['apr2023']", "['math1']['oct2022']")
tail = (tail.replace("AMIE Apr 2023", "AMIE Oct 2022").replace("April 2023", "October 2022")
        .replace("[['apr2023', d['q']", "[['oct2022', d['q']"))
exec(head)

lesson(folder='z22-derivative-at-zero', q='Q1(a)', topic='Continuity & differentiability', title='Does f′(0) exist?', also=[],
 real='A surface can ripple very finely near a point and still have one definite slope there, if the ripples die out fast enough.',
 hint='The curve on the right is trapped between x&sup2; and &minus;x&sup2;, so the secant slope goes to 0.',
 steps=[
 ('Value', 'First find the value of the function at zero.',
  [("At x = 0: f(0) = &minus;${f('1','2')}(0)<sup>2</sup> = 0", "x = 0 belongs to the first part, x &le; 0.")], "g2(0,0)", 'f(0) = 0'),
 ('Left derivative', 'Now the left hand derivative.',
  [("Lf&prime;(0) = lim<sub>h&rarr;0<sup>&minus;</sup></sub> ${f('f(h) &minus; f(0)','h')}", "Definition of the left hand derivative."),
   ("= lim<sub>h&rarr;0<sup>&minus;</sup></sub> (&minus;${f('h','2')}) = 0", "(&minus;h<sup>2</sup>/2) divided by h.")], "g2(-0.4,-0.08)", 'left branch'),
 ('Right derivative', 'For the right side, sine stays between minus one and one.',
  [("Rf&prime;(0) = lim<sub>h&rarr;0<sup>+</sup></sub> ${f('h<sup>2</sup> sin(1/h) &minus; 0','h')} = lim h sin(1/h)", ""),
   ("Since |h sin(1/h)| &le; |h| &rarr; 0, Rf&prime;(0) = 0", "Sandwich theorem. sin(1/h) has no limit, but it is bounded.")], "g2(0.3,-0.017)", 'right branch'),
 ('Conclusion', 'Both sides are equal, so the derivative exists.',
  [("Lf&prime;(0) = Rf&prime;(0) = 0", ""),
   ("<div class='box'>f&prime;(0) exists and f&prime;(0) = 0 &nbsp; (Ans.)</div>", "So the tangent at the origin is the x axis.")], "g2(0,0)", 'slope 0'),
 ],
 draw="""win(-0.6,0.6,-0.25,0.22);frame();clipOn();const F=x=>x<=0?-x*x/2:x*x*Math.sin(1/x);
plot(x=>x*x,mute,1.5,true,0,0.6);plot(x=>-x*x,mute,1.5,true,0,0.6);plot(F,wire,3,false,-0.6,0);plot(F,wire,2,false,0.0005,0.6);
const h=0.03+0.4*Math.abs(Math.cos(performance.now()/3000));ln2(0,0,h,F(h),good,3);pt(h,F(h),red,false,'');pt(0,0,ink,false,'O');c.restore();
tx('h = '+h.toFixed(3)+'   secant slope = '+(F(h)/h).toFixed(3),14,28,ink,14);""")

lesson(folder='z22-arcsin-square-series', q='Q1(b)', topic='Series', title='Series of (sin⁻¹x)²', also=[],
 real='Calculators work out inverse trigonometric values with series like this one.',
 hint='Each extra term brings the polynomial closer to the curve.',
 steps=[
 ('Differentiate', 'Let y be the square of sine inverse x and differentiate once.',
  [("Let y = (sin<sup>&minus;1</sup>x)<sup>2</sup>, so (y)<sub>0</sub> = 0", ""),
   ("y<sub>1</sub> = ${f('2 sin<sup>&minus;1</sup>x','&radic;(1 &minus; x<sup>2</sup>)')}, so (y<sub>1</sub>)<sub>0</sub> = 0", "Chain rule."),
   ("&rArr; (1 &minus; x<sup>2</sup>) y<sub>1</sub><sup>2</sup> = 4y", "Square both sides and use (sin<sup>&minus;1</sup>x)<sup>2</sup> = y.")], "g2(0,0)", 'start'),
 ('Second order', 'Differentiate again to get a simple equation.',
  [("(1 &minus; x<sup>2</sup>) 2y<sub>1</sub>y<sub>2</sub> &minus; 2x y<sub>1</sub><sup>2</sup> = 4y<sub>1</sub>", "Product rule."),
   ("&there4; (1 &minus; x<sup>2</sup>) y<sub>2</sub> &minus; x y<sub>1</sub> &minus; 2 = 0, so (y<sub>2</sub>)<sub>0</sub> = 2", "Divide by 2y<sub>1</sub> (for x &ne; 0; true at 0 by continuity).")], "g2(0.4,0.17)", 'curvature 2'),
 ('Leibnitz', 'Apply Leibnitz theorem n times and put x equal to zero.',
  [("(1 &minus; x<sup>2</sup>) y<sub>n+2</sub> &minus; (2n + 1) x y<sub>n+1</sub> &minus; n<sup>2</sup> y<sub>n</sub> = 0, n &ge; 1", "Leibnitz theorem on both products."),
   ("At x = 0: (y<sub>n+2</sub>)<sub>0</sub> = n<sup>2</sup> (y<sub>n</sub>)<sub>0</sub>", "")], "g2(0.7,0.6)", 'recurrence'),
 ('Coefficients', 'All odd derivatives vanish. Find the even ones.',
  [("(y<sub>1</sub>)<sub>0</sub> = 0 &rArr; all odd derivatives are 0", ""),
   ("(y<sub>4</sub>)<sub>0</sub> = 2<sup>2</sup>&middot;2 = 8, &nbsp; (y<sub>6</sub>)<sub>0</sub> = 4<sup>2</sup>&middot;8 = 128", "Put n = 2 and n = 4.")], "g2(0.85,1.03)", 'even terms'),
 ('Series', 'Put these into Maclaurin series.',
  [("y = (y)<sub>0</sub> + x(y<sub>1</sub>)<sub>0</sub> + ${f('x<sup>2</sup>','2!')}(y<sub>2</sub>)<sub>0</sub> + &hellip;", "Maclaurin theorem."),
   ("<div class='box'>(sin<sup>&minus;1</sup>x)<sup>2</sup> = x<sup>2</sup> + ${f('x<sup>4</sup>','3')} + ${f('8x<sup>6</sup>','45')} + &hellip; , |x| &le; 1</div>", "2/2! = 1, 8/4! = 1/3, 128/6! = 8/45.")], "g2(1,2.47)", 'series'),
 ],
 draw="""win(-1.15,1.15,-0.2,2.7);frame();clipOn();const F=x=>Math.asin(x)**2;plot(F,wire,5,false,-1,1);
const n=Math.floor(performance.now()/1400)%3;const S=x=>x*x+(n>0?x**4/3:0)+(n>1?8*x**6/45:0);plot(S,good,2.5,true,-1,1);c.restore();
tx('orange: (arcsin x)²',14,28,wire,14);tx('green: '+(n+1)+' term(s),  value at 0.8 = '+S(0.8).toFixed(4)+' (true '+F(0.8).toFixed(4)+')',14,50,good,13);""")

lesson(folder='z22-marginal-cost', q='Q1(c)', topic='Differentiation', title='Marginal cost falls as output increases', also=[],
 note='The question gives only b > c. a > 0 and c > 0 are also needed, so they are assumed.',
 real='In many factories each extra unit becomes cheaper to make as output grows.',
 hint='The marginal cost curve always goes down, towards the value a.',
 steps=[
 ('Divide', 'First divide to make the function easy to differentiate.',
  [("f(x) = ${f('ax(x + b)','x + c')} + d, x &ge; 0. Assume a &gt; 0, c &gt; 0; given b &gt; c", "Cost and output are positive quantities."),
   ("f(x) = a[x + (b &minus; c) &minus; ${f('c(b &minus; c)','x + c')}] + d", "Long division of x<sup>2</sup> + bx by x + c.")], "g2(0,5)", 'x = 0'),
 ('Marginal cost', 'Marginal cost is the derivative of total cost.',
  [("MC = ${f('df','dx')} = a[1 + ${f('c(b &minus; c)','(x + c)<sup>2</sup>')}]", "d/dx of &minus;1/(x + c) is 1/(x + c)<sup>2</sup>.")], "g2(2,2.75)", 'marginal cost'),
 ('Rate of change', 'Differentiate marginal cost once more.',
  [("${f('d(MC)','dx')} = &minus;${f('2ac(b &minus; c)','(x + c)<sup>3</sup>')}", "")], "g2(4,2.33)", 'slope'),
 ('Sign', 'The derivative is negative, so marginal cost keeps falling.',
  [("a &gt; 0, c &gt; 0, b &minus; c &gt; 0, x + c &gt; 0 &rArr; ${f('d(MC)','dx')} &lt; 0", "Every factor is positive and there is a minus sign in front."),
   ("<div class='box'>Marginal cost falls continuously as output increases. (Shown)</div>", "It approaches a but never reaches it.")], "g2(9,2.1)", 'still falling'),
 ],
 draw="""win(0,10,0,5.6);frame();clipOn();const M=x=>2*(1+6/((x+2)**2));plot(M,wire,4);ln2(0,2,10,2,mute,1.5,true);
const x=5+4.5*Math.sin(performance.now()/2500);pt(x,M(x),red,false,'');ln2(x,0,x,M(x),mute,1,true);c.restore();
tx('example: a = 2, b = 5, c = 2',14,28,mute,14);tx('output x = '+x.toFixed(2)+'   MC = '+M(x).toFixed(2),14,50,ink,14);""")

lesson(folder='z22-asymptotes-cubic', q='Q2(a)', topic='Asymptotes', title='Three asymptotes of a cubic curve', also=[],
 real='An asymptote shows the straight direction a curved path settles into far away, as in a road transition seen from far off.',
 hint='Green lines are the asymptotes.',
 steps=[
 ('Polynomials', 'Put x equal to one and y equal to m in each group of terms.',
  [("&phi;<sub>3</sub>(m) = 1 + m &minus; m<sup>2</sup> &minus; m<sup>3</sup> = (1 &minus; m)(1 + m)<sup>2</sup>", "Third degree terms."),
   ("&phi;<sub>2</sub>(m) = 2m + 2m<sup>2</sup>, &nbsp; &phi;<sub>1</sub>(m) = m &minus; 3", "Second and first degree terms.")], "g2(0,0)", 'curve'),
 ('Slopes', 'The slopes come from phi three equal to zero.',
  [("&phi;<sub>3</sub>(m) = 0 &rArr; m = 1, &minus;1, &minus;1", "No term is missing at the top degree in y, so there is no vertical asymptote.")], "g2(3,2)", 'slopes'),
 ('Simple root', 'For m equal to one use the simple formula.',
  [("For m = 1: c = &minus;${f('&phi;<sub>2</sub>(1)','&phi;<sub>3</sub>&prime;(1)')} = &minus;${f('4','&minus;4')} = 1", "&phi;<sub>3</sub>&prime;(m) = 1 &minus; 2m &minus; 3m<sup>2</sup>."),
   ("&there4; y = x + 1", "")], "g2(2,3)", 'y = x + 1'),
 ('Double root', 'For the double root we need a quadratic in c.',
  [("For m = &minus;1: ${f('c<sup>2</sup>','2')}&phi;<sub>3</sub>&Prime; + c&phi;<sub>2</sub>&prime; + &phi;<sub>1</sub> = 0", "&phi;<sub>3</sub>&Prime;(&minus;1) = 4, &phi;<sub>2</sub>&prime;(&minus;1) = &minus;2, &phi;<sub>1</sub>(&minus;1) = &minus;4."),
   ("2c<sup>2</sup> &minus; 2c &minus; 4 = 0 &rArr; c = 2, &minus;1", "(c &minus; 2)(c + 1) = 0.")], "g2(-2,4)", 'parallel pair'),
 ('Answer', 'So there are three asymptotes.',
  [("<div class='box'>y = x + 1, &nbsp; y = &minus;x + 2, &nbsp; y = &minus;x &minus; 1 &nbsp; (Ans.)</div>", "The last two are parallel.")], "g2(2,-3)", 'y = -x - 1'),
 ],
 draw="""win(-6,6,-4.56,4.56);frame();clipOn();if(!window.__p){window.__p=[];const F=(x,y)=>x*x*x+x*x*y-x*y*y-y*y*y+2*x*y+2*y*y-3*x+y;
for(let i=0;i<=600;i++){const x=-6+i*0.02;let p=F(x,-4.6);for(let y=-4.58;y<=4.6;y+=0.02){const v=F(x,y);if(v*p<0)window.__p.push([x,y]);p=v}}
for(let j=0;j<=460;j++){const y=-4.6+j*0.02;let p=F(-6,y);for(let x=-5.98;x<=6;x+=0.02){const v=F(x,y);if(v*p<0)window.__p.push([x,y]);p=v}}}
c.fillStyle=wire;window.__p.forEach(p=>c.fillRect(GX(p[0])-1.3,GY(p[1])-1.3,2.6,2.6));
ln2(-6,-5,6,7,good,2,true);ln2(-6,8,6,-4,good,2,true);ln2(-6,5,6,-7,good,2,true);c.restore();
tx('y = x + 1,  y = -x + 2,  y = -x - 1',14,28,good,14);""")

lesson(folder='z22-nth-derivative-log', q='Q2(b)', topic='Successive differentiation', title='nth derivative of x^(n−1) log x', also=[],
 real='A reduction step that repeats itself turns a long calculation into one short formula.',
 hint='Whatever n is, the nth derivative is a constant divided by x.',
 steps=[
 ('First derivative', 'Differentiate once using the product rule.',
  [("y = x<sup>n&minus;1</sup> log x, x &gt; 0", ""),
   ("y<sub>1</sub> = (n &minus; 1) x<sup>n&minus;2</sup> log x + x<sup>n&minus;2</sup>", "x<sup>n&minus;1</sup> times 1/x gives x<sup>n&minus;2</sup>.")], "g2(1,1)", 'x = 1'),
 ('Differentiate again', 'Differentiate the remaining n minus one times.',
  [("y<sub>n</sub> = (n &minus; 1) D<sup>n&minus;1</sup>(x<sup>n&minus;2</sup> log x) + D<sup>n&minus;1</sup>(x<sup>n&minus;2</sup>)", "D means d/dx."),
   ("D<sup>n&minus;1</sup>(x<sup>n&minus;2</sup>) = 0", "A polynomial of degree n &minus; 2 vanishes after n &minus; 1 derivatives.")], "g2(1.5,0.67)", 'one term vanishes'),
 ('Reduction', 'This gives a repeating rule.',
  [("Let I<sub>n</sub> = D<sup>n</sup>(x<sup>n&minus;1</sup> log x). Then I<sub>n</sub> = (n &minus; 1) I<sub>n&minus;1</sub>", "The first term has the same form with n reduced by one.")], "g2(2,0.5)", 'same form'),
 ('Result', 'Repeat down to one and we are done.',
  [("I<sub>n</sub> = (n &minus; 1)(n &minus; 2) &hellip; 2&middot;1&middot;I<sub>1</sub>, &nbsp; I<sub>1</sub> = D(log x) = ${f('1','x')}", ""),
   ("<div class='box'>y<sub>n</sub> = ${f('(n &minus; 1)!','x')} &nbsp; (Ans.)</div>", "Check n = 2: y = x log x, y<sub>2</sub> = 1/x.")], "g2(3,0.33)", 'answer'),
 ],
 draw="""win(0,4,0,8);frame();clipOn();const n=1+Math.floor(performance.now()/1800)%4,k=[1,1,2,6][n-1];
for(let m=1;m<=4;m++){const K=[1,1,2,6][m-1];plot(x=>K/x,line,1.5,false,0.05,4)}plot(x=>k/x,wire,4,false,0.05,4);c.restore();
tx('n = '+n+' :   nth derivative = '+k+' / x',14,28,ink,14);""")

lesson(folder='z22-limit-tan-arctan', q='Q2(c)', topic='Limits', title='A limit solved with series', also=[],
 real='When many terms cancel, engineers expand in a series and keep the first term that survives.',
 hint='The graph approaches 2/9 at x = 0.',
 steps=[
 ('Form', 'Both top and bottom go to zero, so we use series.',
  [("L = lim<sub>x&rarr;0</sub> ${f('tan x tan<sup>&minus;1</sup>x &minus; x<sup>2</sup>','x<sup>6</sup>')} &nbsp; (${f('0','0')} form)", "L&rsquo;Hopital would need six differentiations, so series are quicker.")], "g2(0,0.2222)", 'hole at 0'),
 ('Series', 'Write the two standard series.',
  [("tan x = x + ${f('x<sup>3</sup>','3')} + ${f('2x<sup>5</sup>','15')} + &hellip;", ""),
   ("tan<sup>&minus;1</sup>x = x &minus; ${f('x<sup>3</sup>','3')} + ${f('x<sup>5</sup>','5')} &minus; &hellip;", "")], "g2(0.6,0.233)", 'series'),
 ('Multiply', 'Multiply and collect up to x to the power six.',
  [("tan x tan<sup>&minus;1</sup>x = x<sup>2</sup> + (${f('1','3')} &minus; ${f('1','3')})x<sup>4</sup> + (${f('1','5')} + ${f('2','15')} &minus; ${f('1','9')})x<sup>6</sup> + &hellip;", "Collect equal powers."),
   ("= x<sup>2</sup> + ${f('2x<sup>6</sup>','9')} + &hellip;", "1/5 + 2/15 = 1/3, and 1/3 &minus; 1/9 = 2/9.")], "g2(-0.6,0.233)", 'x⁴ cancels'),
 ('Limit', 'Subtract x squared and divide.',
  [("L = lim<sub>x&rarr;0</sub> (${f('2','9')} + terms in x<sup>2</sup>)", ""),
   ("<div class='box'>L = ${f('2','9')} &nbsp; (Ans.)</div>", "About 0.2222.")], "g2(0,0.2222)", '2/9'),
 ],
 draw="""win(-1.2,1.2,0.15,0.3);frame();clipOn();const F=x=>(Math.tan(x)*Math.atan(x)-x*x)/x**6;plot(F,wire,4,false,-1.2,-0.05);plot(F,wire,4,false,0.05,1.2);
ln2(-1.2,2/9,1.2,2/9,good,1.5,true);const x=0.06+Math.abs(Math.cos(performance.now()/2500));pt(x,F(x),red,false,'');pt(0,2/9,good,true,'2/9');c.restore();
tx('x = '+x.toFixed(3)+'   value = '+F(x).toFixed(4),14,28,ink,14);""")

lesson(folder='z22-curvature-origin', q='Q3(b)', topic='Curvature & pedal equations', title='Radius of curvature of a conic at the origin', also=[],
 real='The circle of curvature is the circle that fits a bend best at one point.',
 hint='The dashed circle has radius &radic;2/4 and touches the curve at O.',
 steps=[
 ('Rewrite', 'Notice that the right side is a perfect square.',
  [("y &minus; x = x<sup>2</sup> + 2xy + y<sup>2</sup> = (x + y)<sup>2</sup> &nbsp; &hellip; (1)", "")], "g2(0,0)", 'origin'),
 ('First derivative', 'Differentiate once and put the origin.',
  [("y&prime; &minus; 1 = 2(x + y)(1 + y&prime;)", "Implicit differentiation."),
   ("At (0, 0): y&prime; = 1", "")], "g2(0.12,0.14)", 'slope 1'),
 ('Second derivative', 'Differentiate again.',
  [("y&Prime; = 2(1 + y&prime;)<sup>2</sup> + 2(x + y) y&Prime;", "Product rule."),
   ("At (0, 0): y&Prime; = 2(1 + 1)<sup>2</sup> = 8", "")], "g2(-0.25,0.25)", 'centre side'),
 ('Radius', 'Use the radius of curvature formula.',
  [("&rho; = ${f('(1 + y&prime;<sup>2</sup>)<sup>3/2</sup>','y&Prime;')} = ${f('2<sup>3/2</sup>','8')}", ""),
   ("<div class='box'>&rho; = ${f('&radic;2','4')} &asymp; 0.354 units &nbsp; (Ans.)</div>", "Centre of curvature is (&minus;0.25, 0.25).")], "g2(-0.25,0.25)", 'radius'),
 ],
 draw="""win(-1.2,1.2,-0.5,1.326);frame();clipOn();const P=s=>[(s-s*s)/2,(s+s*s)/2];
for(let i=0;i<160;i++){const a=P(-2+i*0.025),b=P(-2+(i+1)*0.025);ln2(a[0],a[1],b[0],b[1],wire,4)}
c.strokeStyle=good;c.lineWidth=2;c.setLineDash([6,4]);c.beginPath();c.arc(GX(-0.25),GY(0.25),Math.SQRT2/4*gw/2.4,0,7);c.stroke();c.setLineDash([]);
ln2(0,0,-0.25,0.25,good,2);ln2(-0.4,-0.4,0.6,0.6,mute,1.5,true);const p=P(0.9*Math.sin(performance.now()/2000));pt(p[0],p[1],red,false,'');pt(0,0,ink,false,'O');pt(-0.25,0.25,good,true,'C');c.restore();
tx('rho = √2 / 4 = 0.354',14,28,ink,14);""")

exec(tail)
