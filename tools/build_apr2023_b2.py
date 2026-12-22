# Math-I Apr 2023, batch 2: Q3(b) to Q5(b). Template = lessons/math1/y23-limit-cos/lesson.html
# Run from repo root:  python3 tools/build_apr2023_b2.py   (writes lesson.html files and adds catalog entries)
import re, json, os

TPL = open('lessons/math1/y23-limit-cos/lesson.html', encoding='utf-8').read().replace('\r\n', '\n')
QDATA = json.JSONDecoder().raw_decode(open('assets/questions.js', encoding='utf-8').read().split('=', 1)[1])[0]['math1']['apr2023']
L = []

def lesson(**kw):
    L.append(kw)

# each step: (title, voice, [(script line, detail or '')], pointer x/y as JS, pointer label)
lesson(folder='y23-curvature-cycloid', q='Q3(b)', topic='Curvature & pedal equations', title='Radius of curvature of a cycloid',
 also=[('apr2022', 'Q3(b)', 7)],
 real='A road or gear profile bends by different amounts at different points. The radius of curvature measures that bend.',
 hint='The dashed circle touches the cycloid. Its radius is 8 cos(&theta;/2).',
 steps=[
 ('First derivatives', 'Differentiate x and y with respect to theta.',
  [("Here x = 2(&theta; + sin &theta;), y = 2(1 &minus; cos &theta;)", "These are the parametric equations of the cycloid."),
   ("x&prime; = 2(1 + cos &theta;), &nbsp; y&prime; = 2 sin &theta;", "d(sin &theta;) = cos &theta;, and d(&minus;cos &theta;) = sin &theta;.")], "g2(2*(0.8+Math.sin(0.8)),2*(1-Math.cos(0.8)))", 'point on curve'),
 ('Second derivatives', 'Differentiate once more.',
  [("x&Prime; = &minus;2 sin &theta;, &nbsp; y&Prime; = 2 cos &theta;", "Differentiate x&prime; and y&prime; with respect to &theta;.")], "g2(2*(1.4+Math.sin(1.4)),2*(1-Math.cos(1.4)))", 'slope is turning'),
 ('Formula', 'Write the parametric formula for the radius of curvature.',
  [("&rho; = ${f('(x&prime;<sup>2</sup> + y&prime;<sup>2</sup>)<sup>3/2</sup>','x&prime;y&Prime; &minus; y&prime;x&Prime;')}", "This is the standard formula for a curve given by a parameter.")], "g2(0,4)", 'bend of the curve'),
 ('Numerator', 'Simplify the sum of squares using half angles.',
  [("x&prime;<sup>2</sup> + y&prime;<sup>2</sup> = 4[(1 + cos &theta;)<sup>2</sup> + sin<sup>2</sup> &theta;] = 8(1 + cos &theta;)", "Expand the square and use sin<sup>2</sup>&theta; + cos<sup>2</sup>&theta; = 1."),
   ("= 16 cos<sup>2</sup>(&theta;/2)", "Use 1 + cos &theta; = 2 cos<sup>2</sup>(&theta;/2).")], "g2(0,0)", 'numerator'),
 ('Denominator', 'The denominator becomes eight cos squared of half theta.',
  [("x&prime;y&Prime; &minus; y&prime;x&Prime; = 4(cos &theta; + cos<sup>2</sup> &theta; + sin<sup>2</sup> &theta;)", "Multiply out each product."),
   ("= 4(1 + cos &theta;) = 8 cos<sup>2</sup>(&theta;/2)", "The same half angle identity is used again.")], "g2(-4,1.5)", 'denominator'),
 ('Result', 'Divide, and we get eight cos of half theta.',
  [("&there4; &rho; = ${f('64 cos<sup>3</sup>(&theta;/2)','8 cos<sup>2</sup>(&theta;/2)')}", "(16 cos<sup>2</sup>(&theta;/2))<sup>3/2</sup> = 64 cos<sup>3</sup>(&theta;/2), for &minus;&pi; &lt; &theta; &lt; &pi;."),
   ("<div class='box'>&rho; = 8 cos(&theta;/2) &nbsp; (Ans.)</div>", "The radius is largest (8) at the lowest point &theta; = 0.")], "g2(0,8)", 'centre of circle'),
 ],
 draw="""win(-9,9,-1.5,12.2);frame();clipOn();
const P=t=>[2*(t+Math.sin(t)),2*(1-Math.cos(t))];
for(let i=0;i<120;i++){const a=P(-3.14+6.28*i/120),b=P(-3.14+6.28*(i+1)/120);ln2(a[0],a[1],b[0],b[1],wire,4)}
const th=1.6*Math.sin(performance.now()/2200),p=P(th),C=[2*th-2*Math.sin(th),6+2*Math.cos(th)],r=8*Math.cos(th/2);
c.strokeStyle=good;c.lineWidth=2;c.setLineDash([6,4]);c.beginPath();c.arc(GX(C[0]),GY(C[1]),r*gw/18,0,7);c.stroke();c.setLineDash([]);
ln2(p[0],p[1],C[0],C[1],good,2);pt(p[0],p[1],red,false,'P');pt(C[0],C[1],good,true,'centre');c.restore();
tx('theta = '+th.toFixed(2)+'    rho = 8 cos(theta/2) = '+r.toFixed(2),14,28,ink,14);""")

lesson(folder='y23-euler-verify', q='Q3(c)', topic='Partial derivatives', title='State and verify Euler’s theorem',
 also=[], note='Scan unclear: check this function against the hard copy.',
 real='If every input is scaled together and the output scales by a fixed power, Euler&rsquo;s theorem applies.',
 hint='Along a ray from the origin, u grows in direct proportion to t (degree 1).',
 steps=[
 ('Statement', 'First state Euler’s theorem for a homogeneous function.',
  [("<b>Euler&rsquo;s theorem:</b> if u(x, y) is homogeneous of degree n, then", "Homogeneous of degree n means u(tx, ty) = t<sup>n</sup>u(x, y)."),
   ("x ${pd('u','x')} + y ${pd('u','y')} = nu", "")], "g2(1,0.78)", 'degree n'),
 ('Degree', 'Replace x by t x and y by t y to find the degree.',
  [("u(tx, ty) = ${f('tx(t<sup>3</sup>x<sup>3</sup> &minus; t<sup>3</sup>y<sup>3</sup>)','t<sup>3</sup>x<sup>3</sup> + t<sup>3</sup>y<sup>3</sup>')} = t u(x, y)", "t<sup>3</sup> cancels from top and bottom; one t stays."),
   ("&there4; u is homogeneous of degree n = 1. So we must show x u<sub>x</sub> + y u<sub>y</sub> = u", "")], "g2(2,1.56)", 'double t, double u'),
 ('Substitution', 'Write u as x times a function of y over x.',
  [("Let v = y/x. Then u = x g(v), where g(v) = ${f('1 &minus; v<sup>3</sup>','1 + v<sup>3</sup>')}", "Divide the top and bottom by x<sup>3</sup>.")], "g2(1.5,1.17)", 'u = x g(v)'),
 ('Derivatives', 'Find the two partial derivatives.',
  [("${pd('u','x')} = g(v) + x g&prime;(v)(&minus;${f('y','x<sup>2</sup>')}) = g &minus; v g&prime;", "Product rule, then chain rule with &part;v/&part;x = &minus;y/x<sup>2</sup>."),
   ("${pd('u','y')} = x g&prime;(v) ${f('1','x')} = g&prime;", "Here &part;v/&part;y = 1/x.")], "g2(0.6,0.47)", 'partial derivatives'),
 ('Verify', 'Multiply by x and y and add. We get u.',
  [("x u<sub>x</sub> + y u<sub>y</sub> = xg &minus; xv g&prime; + y g&prime;", ""),
   ("= xg = u &nbsp; (&because; xv = y)", "The two g&prime; terms cancel."),
   ("<div class='box'>x u<sub>x</sub> + y u<sub>y</sub> = u, verified</div>", "This agrees with Euler&rsquo;s theorem for n = 1.")], "g2(2.5,1.94)", 'verified'),
 ],
 draw="""win(0,3,0,2.6);frame();clipOn();const k=(1-0.125)/(1+0.125);plot(t=>k*t,wire,4);
const t=1.5+1.2*Math.sin(performance.now()/1800);pt(t,k*t,red,false,'u = '+(k*t).toFixed(2));ln2(t,0,t,k*t,mute,1.5,true);c.restore();
tx('along x = t, y = t/2 :  u = '+k.toFixed(3)+' t',14,28,ink,14);tx('t = '+t.toFixed(2)+'   t du/dt = u',14,50,good,14);""")

lesson(folder='y23-tangent-hypocycloid', q='Q4(a)', topic='Tangent & normal', title='Tangent to a four-cusped hypocycloid',
 also=[('apr2022', 'Q4(a)', 6)],
 real='A tangent gives the direction of travel at one point of a curved path.',
 hint='The green line touches the curve at (&minus;1, 3&radic;3).',
 steps=[
 ('Check the point', 'First check that the point lies on the curve.',
  [("At (&minus;1, 3&radic;3): (&minus;1)<sup>2/3</sup> + (3&radic;3)<sup>2/3</sup> = 1 + 3 = 4", "3&radic;3 = 3<sup>3/2</sup>, so its 2/3 power is 3.")], "g2(-1,5.196)", 'the point'),
 ('Differentiate', 'Differentiate both sides with respect to x. y is a function of x.',
  [("x<sup>2/3</sup> + y<sup>2/3</sup> = 4", ""),
   ("${f('2','3')} x<sup>&minus;1/3</sup> + ${f('2','3')} y<sup>&minus;1/3</sup> ${f('dy','dx')} = 0", "The chain rule gives the factor dy/dx on the y term."),
   ("&there4; ${f('dy','dx')} = &minus;(${f('y','x')})<sup>1/3</sup>", "")], "g2(-2.83,2.83)", 'implicit curve'),
 ('Slope', 'Put the point into the derivative. The slope is root three.',
  [("m = &minus;(${f('3&radic;3','&minus;1')})<sup>1/3</sup> = &radic;3", "The real cube root of 3&radic;3 is &radic;3. (Apr 2022 asked only for this slope.)")], "g2(-2,3.46)", 'slope = √3'),
 ('Tangent', 'Use the point slope form to get the tangent.',
  [("y &minus; 3&radic;3 = &radic;3 (x + 1)", "Point slope form: y &minus; y<sub>1</sub> = m(x &minus; x<sub>1</sub>)."),
   ("<div class='box'>y = &radic;3 x + 4&radic;3 &nbsp; (Ans.)</div>", "It meets the x axis at (&minus;4, 0) and the y axis at (0, 4&radic;3).")], "g2(-4,0)", 'tangent line'),
 ],
 draw="""win(-11.9,11.9,-9,9);frame();clipOn();
const A=t=>[8*Math.cos(t)**3,8*Math.sin(t)**3];
for(let i=0;i<200;i++){const a=A(6.2832*i/200),b=A(6.2832*(i+1)/200);ln2(a[0],a[1],b[0],b[1],wire,4)}
plot(x=>Math.sqrt(3)*x+4*Math.sqrt(3),good,3);pt(-1,3*Math.sqrt(3),red,false,'(-1, 3√3)');pt(-4,0,good,false,'-4');c.restore();
tx('x^(2/3) + y^(2/3) = 4',14,28,ink,14);tx('tangent: y = √3 x + 4√3',14,50,good,14);""")

lesson(folder='y23-max-profit', q='Q4(b)', topic='Maxima & minima', title='Maximum daily profit of an oil refinery',
 also=[], note='The question does not state the money unit.',
 real='A plant should not simply produce more: beyond a point, extra barrels reduce profit.',
 hint='The top of the parabola is the maximum profit.',
 steps=[
 ('Function', 'The profit is a quadratic in the number of barrels.',
  [("P = 8x &minus; 0.02x<sup>2</sup>, x = number of barrels, x &ge; 0", "The graph is a parabola opening downward.")], "g2(80,512)", 'profit curve'),
 ('Stationary point', 'Differentiate and set the derivative to zero.',
  [("${f('dP','dx')} = 8 &minus; 0.04x", ""),
   ("For max. or min., ${f('dP','dx')} = 0 &rArr; x = 200", "0.04x = 8, so x = 8/0.04 = 200.")], "g2(200,800)", 'flat tangent'),
 ('Test', 'The second derivative is negative, so this is a maximum.',
  [("${f('d<sup>2</sup>P','dx<sup>2</sup>')} = &minus;0.04 &lt; 0", "A negative second derivative means the curve bends downward."),
   ("&there4; P is maximum at x = 200", "")], "g2(200,800)", 'maximum'),
 ('Value', 'Put two hundred into the profit formula.',
  [("P<sub>max</sub> = 8(200) &minus; 0.02(200)<sup>2</sup> = 1600 &minus; 800", ""),
   ("<div class='box'>200 barrels per day; maximum profit = 800 (money units)</div>", "Units are not given in the question.")], "g2(200,800)", '800'),
 ],
 draw="""win(0,420,0,960);frame();clipOn();const P=x=>8*x-0.02*x*x;plot(P,wire,4);ln2(200,0,200,800,mute,1.5,true);ln2(120,800,280,800,good,2.5);
const x=200+190*Math.sin(performance.now()/2000);pt(x,P(x),red,false,'');pt(200,800,good,false,'(200, 800)');c.restore();
tx('x = '+x.toFixed(0)+' barrels    P = '+P(x).toFixed(0),14,28,ink,14);""")

lesson(folder='y23-graph-piecewise', q='Q4(c)', topic='Maxima & minima', title='Graph, limits and inflection of a piecewise function',
 also=[('apr2022', 'Q4(c)', 7)],
 real='A motion can change its rule at one instant; the graph then changes the way it bends.',
 hint='Left part bends upward, right part bends downward.',
 steps=[
 ('Graph points', 'Make a few points for each part of the function.',
  [("f(x) = ${f('1','2')}x<sup>2</sup> (x &le; 0); &nbsp; &minus;x<sup>2</sup> (x &gt; 0)", ""),
   ("Points: (&minus;2, 2), (&minus;1, 0.5), (0, 0), (1, &minus;1), (2, &minus;4)", "Draw a smooth half parabola on each side of the origin.")], "g2(-2,2)", 'left branch'),
 ('Limits', 'Find the limits at both ends.',
  [("lim<sub>x&rarr;&minus;&infin;</sub> f(x) = lim ${f('x<sup>2</sup>','2')} = +&infin;", "A square is positive, however negative x is."),
   ("lim<sub>x&rarr;&infin;</sub> f(x) = lim (&minus;x<sup>2</sup>) = &minus;&infin;", "")], "g2(2,-4)", 'goes down'),
 ('Extrema', 'The first derivative never turns positive, so there is no extremum.',
  [("f&prime;(x) = x (x &lt; 0); &nbsp; &minus;2x (x &gt; 0); &nbsp; f&prime;(0) = 0", "Both one sided derivatives at 0 are 0."),
   ("f&prime;(x) &lt; 0 for all x &ne; 0, so f is decreasing: <b>no relative extrema</b>", "x = 0 is stationary but the sign of f&prime; does not change.")], "g2(0,0)", 'flat, not an extremum'),
 ('Inflection', 'The concavity changes at the origin.',
  [("f&Prime;(x) = 1 &gt; 0 (x &lt; 0): concave up", ""),
   ("f&Prime;(x) = &minus;2 &lt; 0 (x &gt; 0): concave down", ""),
   ("&there4; <b>(0, 0) is a point of inflection</b>", "f is continuous at 0 and the concavity changes there, though f&Prime;(0) does not exist.")], "g2(0,0)", 'inflection (0,0)'),
 ('Asymptotes', 'There are no asymptotes.',
  [("No vertical asymptote (f is finite everywhere) and f(x)/x is unbounded", "So there is also no horizontal or slant asymptote."),
   ("<div class='box'>Limits +&infin;, &minus;&infin;; no extrema; inflection (0, 0); no asymptote</div>", "")], "g2(-3,4.5)", 'no asymptote'),
 ],
 draw="""win(-3.6,3.6,-7,7);frame();clipOn();const F=x=>x<=0?x*x/2:-x*x;plot(x=>x*x/2,wire,4,false,-3.6,0);plot(x=>-x*x,good,4,false,0,3.6);
const x=2.4*Math.sin(performance.now()/2000);const m=x<=0?x:-2*x;ln2(x-0.6,F(x)-0.6*m,x+0.6,F(x)+0.6*m,mute,2);pt(x,F(x),red,false,'');pt(0,0,ink,false,'(0,0)');c.restore();
tx('slope at x = '+x.toFixed(2)+' is '+m.toFixed(2),14,28,ink,14);tx('orange: x²/2     green: −x²',14,50,mute,14);""")

lesson(folder='y23-parallelogram-diagonals', q='Q5(a)', topic='Vectors', title='Diagonals of a parallelogram bisect each other',
 also=[],
 real='In a parallelogram linkage, the two diagonals always cross at their common middle.',
 hint='Both diagonals pass through the same midpoint M.',
 steps=[
 ('Set up', 'Take the position vectors of the four vertices.',
  [("Let ABCD be a parallelogram with position vectors <b>a</b>, <b>b</b>, <b>c</b>, <b>d</b>", "Position vectors are measured from any origin O.")], "g2(1,1)", 'A'),
 ('Condition', 'Opposite sides of a parallelogram are equal vectors.',
  [("<span style='text-decoration:overline'>AB</span> = <span style='text-decoration:overline'>DC</span> &rArr; <b>b</b> &minus; <b>a</b> = <b>c</b> &minus; <b>d</b>", "Equal in length and in direction."),
   ("&there4; <b>a</b> + <b>c</b> = <b>b</b> + <b>d</b> &nbsp; &hellip; (1)", "")], "g2(4,1)", 'AB = DC'),
 ('Midpoints', 'Write the midpoint of each diagonal.',
  [("Midpoint of AC = ${f('<b>a</b> + <b>c</b>','2')}", "The midpoint of two points is half the sum of their position vectors."),
   ("Midpoint of BD = ${f('<b>b</b> + <b>d</b>','2')}", "")], "g2(5,3)", 'midpoint M'),
 ('Conclusion', 'By equation one the two midpoints are the same point.',
  [("By (1), ${f('<b>a</b> + <b>c</b>','2')} = ${f('<b>b</b> + <b>d</b>','2')}", "Divide both sides of (1) by 2."),
   ("<div class='box'>The diagonals AC and BD bisect each other. (Proved)</div>", "One common midpoint means each diagonal cuts the other in half.")], "g2(5,3)", 'same point'),
 ],
 draw="""win(0,10,0,7.6);frame();clipOn();const s=1.2*Math.sin(performance.now()/1800);
const A=[1,1],B=[7,1],C=[9+s-1,5],D=[B[0]*0+A[0]+C[0]-B[0],5];const Q=[A,B,C,D];
Q.forEach((p,i)=>{const q=Q[(i+1)%4];ln2(p[0],p[1],q[0],q[1],ink,3)});ln2(A[0],A[1],C[0],C[1],wire,3);ln2(B[0],B[1],D[0],D[1],good,3);
['A','B','C','D'].forEach((n,i)=>pt(Q[i][0],Q[i][1],ink,false,n));pt((A[0]+C[0])/2,(A[1]+C[1])/2,red,false,'M');c.restore();
tx('AM = MC   and   BM = MD',14,28,ink,14);""")

lesson(folder='y23-linear-dependence', q='Q5(b)', topic='Vectors', title='Linear dependence of four vectors',
 also=[],
 real='In space only three independent directions exist, so a fourth force direction can be built from the other three.',
 hint='2a &minus; b + 3c + d closes back to the origin. Drag to rotate.',
 steps=[
 ('Idea', 'Four vectors in three dimensions are always dependent. We find the relation.',
  [("Four vectors in 3-D space are always linearly dependent.", "At most three vectors can be independent in 3-D."),
   ("Let <b>d</b> = x<b>a</b> + y<b>b</b> + z<b>c</b>", "This works because a, b, c are independent (checked below).")], "g3(O)", 'origin'),
 ('Equations', 'Compare the i, j and k components.',
  [("2x + y &minus; 2z = 3 &nbsp; &hellip; (1)", "i components."),
   ("&minus;x + 3y + z = 2 &nbsp; &hellip; (2)", "j components."),
   ("x &minus; 2y &minus; 3z = 5 &nbsp; &hellip; (3)", "k components.")], "g3([4,-2,2])", '2a'),
 ('Eliminate', 'Eliminate x to get two equations in y and z.',
  [("(1) + 2&times;(2): &nbsp; 7y = 7 &rArr; y = 1", "Here both x and z cancel."),
   ("(2) + (3): &nbsp; y &minus; 2z = 7 &rArr; z = &minus;3", "Put y = 1.")], "g3([3,-5,4])", '−b'),
 ('Solve', 'Put y and z back to find x.',
  [("From (1): 2x + 1 + 6 = 3 &rArr; x = &minus;2", ""),
   ("Determinant of a, b, c = &minus;14 &ne; 0, so the solution is unique", "Rows (2,&minus;1,1), (1,3,&minus;2), (&minus;2,1,&minus;3).")], "g3([-3,-2,-5])", '+3c'),
 ('Relation', 'So d equals minus two a, plus b, minus three c.',
  [("<b>d</b> = &minus;2<b>a</b> + <b>b</b> &minus; 3<b>c</b>", ""),
   ("<div class='box'>Linearly dependent: 2<b>a</b> &minus; <b>b</b> + 3<b>c</b> + <b>d</b> = 0</div>", "Check i: 4 &minus; 1 &minus; 6 + 3 = 0. j: &minus;2 &minus; 3 + 3 + 2 = 0. k: 2 + 2 &minus; 9 + 5 = 0.")], "g3(O)", 'closed loop'),
 ],
 draw="""arrow(O,[5,0,0],line,1,false,'x');arrow(O,[0,5,0],line,1,false,'y');arrow(O,[0,0,5],line,1,false,'z');
const p1=[4,-2,2],p2=[3,-5,4],p3=[-3,-2,-5];arrow(O,p1,wire,4,false,'2a');arrow(p1,p2,red,4,false,'−b');arrow(p2,p3,good,4,false,'3c');arrow(p3,O,ink,4,false,'d');dot(O,ink,'O');
tx('2a − b + 3c + d = 0',14,28,ink,14);if(!drag)yaw+=0.0025;""")

def q(s): return json.dumps(s, ensure_ascii=False)
def tpl_js(s): return '`' + s + '`'   # script lines use ${f(..)} helpers

def sub1(s, a, b, new):
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]

for d in L:
    qq = QDATA[d['q']]; marks = qq[0]; text = re.sub(r'\s*<br><em>.*?</em>', '', qq[1])
    num, part = re.match(r'Q(\d)\((\w)\)', d['q']).groups()
    label = 'AMIE Apr 2023 ' + d['q']
    also = ''.join(' &middot; also Apr 2022 %s' % a[1] for a in d['also'])
    s = TPL
    s = re.sub(r'<title>.*?</title>', lambda m: '<title>%s</title>' % d['title'], s)
    s = re.sub(r'<meta name="claude:search" content=".*?">', lambda m: '<meta name="claude:search" content="%s. AMIE Mathematics-I April 2023 %s, solved in exam style with a figure and voice.">' % (d['title'], d['q']), s)
    note = '<p class="tag">&#9888; %s</p>' % d['note'] if d.get('note') else ''
    head = ('<div class="tag">Mathematics-I &middot; %s &middot; %s%s</div>\n<h1>%s</h1>\n' % (d['topic'], label, also, d['title']) +
      '<!--examq--><div class="card exq" style="margin:12px 0"><span class="tag">Question - %s Q. No. %s(%s) - %d marks</span><div class="exr"><div class="exb"><b class="exl">(%s)</b>%s</div><span class="exm">(%d)</span></div>%s</div><!--/examq-->\n' % ('AMIE Apr 2023', num, part, marks, part, text, marks, note) +
      '<div class="card rl"><b>Real life:</b> %s</div>\n' % d['real'] +
      '<div class="split"><div><canvas id="cv" width="520" height="520" aria-label="%s"></canvas><div id="hint">%s</div></div>\n' % (re.sub(r'&\w+;', '', d['hint']), d['hint']) +
      '<div class="card" id="solcard"><h3>Answer script (BUET pattern) <span class="tag">%s &middot; %d marks</span></h3><div id="sol"></div></div></div>\n' % (label, marks))
    s = sub1(s, '<div class="tag">Mathematics-I', '<div class="card" id="story"', head)
    S = d['steps']
    sol = []
    for i, st in enumerate(S):
        lines = [tpl_js(a) for a, _ in st[2]]
        if i == 0: lines.insert(0, q("<div class='ttl'>Ans. to the Q. No. %s(%s)</div>" % (num, part)))
        sol.append('[' + ','.join(lines) + ']')
    det = [([''] if i == 0 else []) + [b for _, b in st[2]] for i, st in enumerate(S)]
    s = sub1(s, 'const SOL=', 'const css=', 'const SOL=[%s];\nconst N=%s;\nconst T=%s;\n' % (','.join(sol), q([x[1] for x in S]), q(['Step %d: %s' % (i + 1, x[0]) for i, x in enumerate(S)])))
    s = sub1(s, 'function draw(){', '\n(function loop', "function draw(){const ink=css('--ink'),mute=css('--mute'),wire=css('--wire'),good=css('--good'),red=css('--red'),line=css('--line');c.clearRect(0,0,520,520);\n" + d['draw'] + '\n}')
    ptr = ','.join('()=>[[0,%s,%s]]' % (x[3], q(x[4])) for x in S)
    s = sub1(s, '<script>PTR=', '</script><script src="../../../assets/lesson-ui.js">', '<script>PTR=function(st){return [%s][st]()};' % ptr)
    i = s.index('<script>window.DETAILS='); j = s.index('</script>', i)
    s = s[:i] + '<script>window.DETAILS=' + q(det) + ';' + s[j:]
    os.makedirs('lessons/math1/' + d['folder'], exist_ok=True)
    open('lessons/math1/%s/lesson.html' % d['folder'], 'w', encoding='utf-8').write(s)

# catalog: text patch only (the file has hand edits, so do not regenerate it)
raw = open('assets/catalog.js', 'rb').read().decode('utf-8')
start = raw.index('window.AMIE = ') + len('window.AMIE = ')
A, n = json.JSONDecoder().raw_decode(raw[start:])
ls = A['math1']['lessons']
for d in L:
    if not any(l['folder'] == d['folder'] for l in ls):
        ls.append({'folder': d['folder'], 'title': d['title'], 'topic': d['topic'], 'qs': [['apr2023', d['q'], QDATA[d['q']][0]]] + [list(a) for a in d['also']]})
# repeated Apr 2022 questions already solved by earlier lessons
for folder, key in [('y23-asymptotes', 'Q2(a)'), ('y23-subtangent-subnormal', 'Q3(a)')]:
    for l in ls:
        if l['folder'] == folder and ['apr2022', key, 6] not in l['qs']: l['qs'].append(['apr2022', key, 6])
open('assets/catalog.js', 'wb').write((raw[:start] + json.dumps(A) + raw[start + n:]).encode('utf-8'))
print(len(L), 'lessons;', len(ls), 'math1 lessons in catalog')
