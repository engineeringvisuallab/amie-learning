#!/usr/bin/env python3
"""Mathematics-II data (single source): papers, topics, lessons (catalog) and the PRINTED questions.
Each question part is stored as the HTML of the exam card exactly as printed: label, wording, marks in the right margin.
Used by tools/build_math2.py (writes assets/questions_math2.js, patches assets/catalog.js, subject page, nav, home).
Solutions (lessons) come later: add them to LESSONS (folder, title, topic, [(paper, 'Qn(x)', marks)])."""

def fr(n, d): return '<span class="fr"><span>%s</span><span>%s</span></span>' % (n, d)
def sq(x): return '&radic;<span style="border-top:1px solid currentColor">%s</span>' % x
def lim(lo, hi): return '&int;<sub>%s</sub><sup>%s</sup>' % (lo, hi)
INT = '&int;'
def part(label, body, marks, subs=''):
    return '<div class="exr"><div class="exb"><b class="exl">%s</b>%s%s</div><span class="exm">(%s)</span></div>' % (label, body, subs, marks)
def sub(label, body, marks=None):
    m = '<span class="exm">(%s)</span>' % marks if marks else ''
    return '<div class="exs"><div><b class="exl">%s</b>%s</div>%s</div>' % (label, body, m)

# ------------------------------------------------------------------ papers
PAPERS = [
 dict(id='oct2024', short='Oct 2024', label='October 2024',
      info='Section A (New) \u00b7 dated 11/03/2025 \u00b7 full marks 100 \u00b7 3 hours \u00b7 answer any 5 of 7',
      parts={'1': 'abc', '2': 'ab', '3': 'abc', '4': 'abc', '5': 'ab', '6': 'ab', '7': 'ab'},
      intro={'1': 'Workout the following integrals:', '5': '', '6': '', '7': ''}),
 dict(id='oct2023', short='Oct 2023', label='October 2023',
      info='Section A (New) \u00b7 dated 28/11/2023 \u00b7 full marks 100 \u00b7 3 hours \u00b7 answer any 5 of 7',
      parts={'1': 'abc', '2': 'ab', '3': 'abc', '4': 'abc', '5': 'ab', '6': 'ab', '7': 'ab'},
      intro={'1': 'Workout the following:'}),
]
TOPICS = ['Integration', 'Reduction formulae', 'Definite integrals', 'Beta and Gamma functions', 'Area, volume and arc length',
          'Numerical integration', 'First order differential equations', 'Higher order differential equations']
LESSONS = [   # (folder, title, topic, [(paper, 'Qn(x)', marks)])  -- voice lessons, see HANDOFF 17 for the full plan A1..A23
 ('integral-sqrt-quadratic', 'Integral of a cubic over the square root of a quadratic: divide, substitute, standard form', 'Integration', [('oct2024', 'Q1(a)', 6)]),
 ('integral-tan-half-substitution', 'The half-angle substitution t = tan(x/2) and partial fractions', 'Integration', [('oct2024', 'Q1(b)', 7)]),
 ('integral-by-parts-quotient', 'x squared over (x sin x + cos x) squared: a hidden derivative and integration by parts', 'Integration', [('oct2024', 'Q1(c)', 7)]),
 ('integral-partial-fractions-ab', 'One over x squared (a + bx) squared: squaring a partial-fraction identity', 'Integration', [('oct2023', 'Q1(a)', 7)]),
 ('integral-sqrt-completing-square', 'One over the square root of 2 + 3x - 2x squared: complete the square, inverse sine', 'Integration', [('oct2023', 'Q1(b)', 6)]),
 ('integral-exponential-half-angle', 'e^x (1 - sin x) / (1 - cos x): the e^x [f + f prime] shortcut', 'Integration', [('oct2023', 'Q1(c)', 7)]),
 ('reduction-sin-and-tan-powers', 'Reduction formulae for sin^n x and tan^n x, value for n = 5', 'Reduction formulae', [('oct2024', 'Q2(a)', 12)]),
 ('reduction-sin-m-cos-n', 'Reduction formula for sin^m x cos^n x and its use for sin^3 x cos^2 x', 'Reduction formulae', [('oct2023', 'Q2(a)', 12)]),
 ('definite-integral-properties', 'The mirror trick for integrals from 0 to pi/2: sin x / (sin x + cos x) and its root version', 'Definite integrals', [('oct2024', 'Q2(b)', 8), ('oct2023', 'Q2(b)', 8)]),
 ('limit-of-sum-as-integral', 'A limit of a long product as a definite integral: both answers 4/e', 'Definite integrals', [('oct2024', 'Q3(a)', 6), ('oct2023', 'Q3(a)', 6)]),
 ('beta-gamma-relation', 'Beta and Gamma functions: definitions and the relation B(m, n) = G(m)G(n)/G(m + n)', 'Beta and Gamma functions', [('oct2024', 'Q3(c)', 7)]),
 ('gamma-half-gaussian', 'Gamma(1/2) = root pi and the area under the bell curve e^(-x^2)', 'Beta and Gamma functions', [('oct2023', 'Q3(c)', 7)]),
 ('area-between-curves', 'Area between curves: the triangle between three lines, and parabola with a line', 'Area, volume and arc length', [('oct2024', 'Q3(b)', 7), ('oct2023', 'Q3(b)', 7)]),
 ('volume-of-revolution', 'Volume of revolution: cylindrical shells and washers', 'Area, volume and arc length', [('oct2024', 'Q4(a)', 6), ('oct2023', 'Q4(c)', 6)]),
 ('cardioid-length-and-area', 'The cardioid: arc length of r = 1 + cos(theta) and area of r = 2(1 + cos(theta))', 'Area, volume and arc length', [('oct2024', 'Q4(b)', 6), ('oct2023', 'Q4(b)', 7)]),
 ('area-parabola-circle', 'Area between the parabola y^2 = ax and the circle x^2 + y^2 = 2ax', 'Area, volume and arc length', [('oct2023', 'Q4(a)', 7)]),
 ('trapezoid-and-simpson', 'Trapezoidal and Simpson rules: 1/(1 + x^2) and 3/(4 + t^2)', 'Numerical integration', [('oct2024', 'Q4(c)', 8), ('oct2023', 'Q5(a)', 8)]),
 ('form-ode-eliminate-constants', 'Forming an ODE by eliminating constants: y = a e^(3x) + b e^(-2x) + sin 5x', 'First order differential equations', [('oct2024', 'Q5(a)', 6)]),
 ('first-order-ode-oct24', 'First-order equations: homogeneous with a shifted origin, and a linear equation with y(1) = 1', 'First order differential equations', [('oct2024', 'Q5(b)', 14)]),
 ('first-order-ode-oct23', 'First-order equations: separable, homogeneous, and y = 2px + p^2 y', 'First order differential equations', [('oct2023', 'Q5(b)', 12), ('oct2023', 'Q7(a)', 10)]),
 ('constant-coefficient-ode', 'Constant coefficients: the initial value problem and (D^4 - 1)y = x sin x', 'Higher order differential equations', [('oct2024', 'Q6(a)', 10), ('oct2023', 'Q6(a)', 10)]),
 ('cauchy-euler-ode', 'Cauchy\u2019s (Euler\u2019s) equation: substitute x = e^z', 'Higher order differential equations', [('oct2024', 'Q6(b)', 10), ('oct2023', 'Q6(b)', 10)]),
 ('ode-y-absent-and-factorised-operators', 'Equations with y absent, and factorisation of operators', 'Higher order differential equations', [('oct2024', 'Q7(a)', 8), ('oct2024', 'Q7(b)', 12), ('oct2023', 'Q7(b)', 10)]),
]

# ------------------------------------------------------------------ printed questions
Q = {'oct2024': {}, 'oct2023': {}}
def q(p, k, m, html): Q[p][k] = (m, html)

# ===== October 2024 (paper dated 11/03/2025)
q('oct2024', 'Q1(a)', 6, part('(a)', INT + fr('x<sup>3</sup> + 6x<sup>2</sup> + 9x &minus; 1', sq('x<sup>2</sup> + 4x + 1')) + ' <i>dx</i>', 6))
q('oct2024', 'Q1(b)', 7, part('(b)', INT + fr('<i>dx</i>', 'sin x (2 + cos x &minus; 2 sin x)'), 7))
q('oct2024', 'Q1(c)', 7, part('(c)', INT + fr('x<sup>2</sup>', '(x sin x + cos x)<sup>2</sup>') + ' <i>dx</i>', 7))
q('oct2024', 'Q2(a)', 12, part('(a)', 'Use reduction formula to evaluate',
   12, sub('(i)', lim('0', '&pi;/2') + ' sin<sup>5</sup> x <i>dx</i>,') + sub('(ii)', lim('0', '&pi;/2') + ' tan<sup>5</sup> ' + fr('x', '2') + ' <i>dx</i>')))
q('oct2024', 'Q2(b)', 8, part('(b)', 'Evaluate ' + lim('0', '&pi;/2') + fr('sin x', 'sin x + cos x') + ' <i>dx</i> by using the properties of definite integrals.', 8))
q('oct2024', 'Q3(a)', 6, part('(a)', 'Use definite integral to evaluate lim<sub><i>n</i>&rarr;&infin;</sub> [ (1 + ' + fr('1', 'n') + ')(1 + ' + fr('2', 'n') + ')<sup>1/n</sup> (1 + ' + fr('3', 'n') + ')<sup>1/n</sup> &hellip; (1 + ' + fr('n', 'n') + ')<sup>1/n</sup> ].', 6))
q('oct2024', 'Q3(b)', 7, part('(b)', 'Sketch the region bounded by the graphs of y = 2x &minus; 1, y = &minus;2x + 3, x = 2. Then find the area of the region.', 7))
q('oct2024', 'Q3(c)', 7, part('(c)', 'Define Beta and Gamma functions. Find the relation between them.', 7))
q('oct2024', 'Q4(a)', 6, part('(a)', 'Use cylindrical shells to find the volume of the solid generated when the region enclosed by y = x<sup>2</sup>, x = 1, y = 0 is revolved about the x-axis.', 6))
q('oct2024', 'Q4(b)', 6, part('(b)', 'Find the total arc length of the cardioid r = 1 + cos &theta;.', 6))
q('oct2024', 'Q4(c)', 8, part('(c)', 'Evaluate ' + lim('0', '1') + fr('<i>dx</i>', '1 + x<sup>2</sup>') + ' by using Trapezoidal&rsquo;s and Simpson&rsquo;s rule taking h = 0.25.', 8))
q('oct2024', 'Q5(a)', 6, part('(a)', 'Form an ordinary differential equation of the least order by eliminating arbitrary constants a, b from y = ae<sup>3x</sup> + be<sup>&minus;2x</sup> + sin 5x.', 6))
q('oct2024', 'Q5(b)', 14, part('(b)', 'Solve the following equations:', '14',
   sub('(i)', fr('dy', 'dx') + ' + ' + fr('x &minus; y &minus; 2', 'x &minus; 2y &minus; 3') + ' = 0', 6) +
   sub('(ii)', fr('dy', 'dx') + ' = ' + fr('x' + sq('x<sup>2</sup> &minus; 1') + ' + y', sq('x<sup>2</sup> &minus; 1')) + ', given y(1) = 1.', 8)).replace('<span class="exm">(14)</span>', ''))
q('oct2024', 'Q6(a)', 10, part('(a)', 'Solve the initial value problem<div style="text-align:center;margin:8px 0">' + fr('d<sup>2</sup>y', 'dx<sup>2</sup>') + ' &minus; 2' + fr('dy', 'dx') + ' + y = x<sup>2</sup> + 4x</div>together with the initial conditions y(0) = 1 and y&prime;(0) = 0.', 10))
q('oct2024', 'Q6(b)', 10, part('(b)', 'Solve: (x<sup>2</sup>D<sup>2</sup> &minus; 23xD + 5)y = x<sup>2</sup> sin(ln x), where D &equiv; ' + fr('d', 'dx') + '.', 10))
q('oct2024', 'Q7(a)', 8, part('(a)', 'Solve x' + fr('d<sup>3</sup>y', 'dx<sup>3</sup>') + ' + ' + fr('d<sup>2</sup>y', 'dx<sup>2</sup>') + ' = 12x, where the dependent variable y is absent explicitly.', 8))
q('oct2024', 'Q7(b)', 12, part('(b)', 'Solve the differential equation<div style="text-align:center;margin:8px 0">[(x + 2)D<sup>2</sup> &minus; (2x + 5)D + 2]y = (x + 1)e<sup>x</sup></div>by the method based on the factorization of operators.', 12))

# ===== October 2023 (paper dated 28/11/2023)
q('oct2023', 'Q1(a)', 7, part('(a)', INT + fr('<i>dx</i>', 'x<sup>2</sup> (a + bx)<sup>2</sup>'), 7))
q('oct2023', 'Q1(b)', 6, part('(b)', INT + fr('<i>dx</i>', sq('2 + 3x &minus; 2x<sup>2</sup>')), 6))
q('oct2023', 'Q1(c)', 7, part('(c)', INT + ' e<sup>x</sup> ' + fr('1 &minus; sin x', '1 &minus; cos x') + ' <i>dx</i>.', 7))
q('oct2023', 'Q2(a)', 12, part('(a)', 'Obtain a reduction formula for ' + INT + ' sin<sup><i>m</i></sup> x cos<sup><i>n</i></sup> x <i>dx</i> and hence find ' + INT + ' sin<sup>3</sup> x cos<sup>2</sup> x <i>dx</i>.', 12))
q('oct2023', 'Q2(b)', 8, part('(b)', 'Evaluate ' + lim('0', '&pi;/2') + fr(sq('sin x'), sq('sin x') + ' + ' + sq('cos x')) + ' <i>dx</i>.', 8))
q('oct2023', 'Q3(a)', 6, part('(a)', 'Evaluate lim<sub><i>n</i>&rarr;&infin;</sub> { (1 + ' + fr('1', 'n<sup>2</sup>') + ')<sup>' + fr('2', 'n<sup>2</sup>') + '</sup> (1 + ' + fr('2<sup>2</sup>', 'n<sup>2</sup>') + ')<sup>' + fr('4', 'n<sup>2</sup>') + '</sup> (1 + ' + fr('3<sup>2</sup>', 'n<sup>2</sup>') + ')<sup>' + fr('6', 'n<sup>2</sup>') + '</sup> &hellip; (1 + ' + fr('n<sup>2</sup>', 'n<sup>2</sup>') + ')<sup>' + fr('2n', 'n<sup>2</sup>') + '</sup> } using definite integrals.', 6))
q('oct2023', 'Q3(b)', 7, part('(b)', 'Sketch the region bounded by the graphs of y<sup>2</sup> = 4x and y = 2x &minus; 4. Then find the area of the region by integration.', 7))
q('oct2023', 'Q3(c)', 7, part('(c)', 'Prove that &Gamma;(' + fr('1', '2') + ') = &radic;&pi; then evaluate ' + lim('&minus;&infin;', '&infin;') + ' e<sup>&minus;x<sup>2</sup></sup> <i>dx</i> using the result of &Gamma;(' + fr('1', '2') + ').', 7))
q('oct2023', 'Q4(a)', 7, part('(a)', 'Find the area above the x-axis, included between the parabola y<sup>2</sup> = ax and the circle x<sup>2</sup> + y<sup>2</sup> = 2ax.', 7))
q('oct2023', 'Q4(b)', 7, part('(b)', 'Sketch the graph and find the area bounded by the cardioid r = 2(1 + cos&theta;).', 7))
q('oct2023', 'Q4(c)', 6, part('(c)', 'Find the volume of the solid generated when the region between the graphs of the equations y = 1 + x<sup>2</sup> and y = x over the interval [0, 2] is revolved about the x-axis.', 6))
q('oct2023', 'Q5(a)', 8, part('(a)', 'Evaluate ' + lim('&minus;2', '2') + fr('3', '4 + t<sup>2</sup>') + ' <i>dt</i> with h = 0.5 by Simpson&rsquo;s ' + fr('1', '3') + ' rule. Also compare the result with exact value of integral.', 8))
q('oct2023', 'Q5(b)', 12, part('(b)', 'Solve the differential equations:', '',
   sub('(i)', '(y &minus; px)x = y, where p = ' + fr('dy', 'dx'), 6) + sub('(ii)', '(2' + sq('xy') + ' &minus; x) <i>dy</i> + y <i>dx</i> = 0', 6)).replace('<span class="exm">()</span>', ''))
q('oct2023', 'Q6(a)', 10, part('(a)', 'Solve: (D<sup>4</sup> &minus; 1)y = x sin x.', 10))
q('oct2023', 'Q6(b)', 10, part('(b)', 'Solve the differential equation x<sup>4</sup>' + fr('d<sup>3</sup>y', 'dx<sup>3</sup>') + ' + 2x<sup>3</sup>' + fr('d<sup>2</sup>y', 'dx<sup>2</sup>') + ' &minus; x<sup>2</sup>' + fr('dy', 'dx') + ' + xy = 1.', 10))
q('oct2023', 'Q7(a)', 10, part('(a)', 'Solve y = 2px + p<sup>2</sup>y.', 10))
q('oct2023', 'Q7(b)', 10, part('(b)', 'Solve the differential equation [xD<sup>2</sup> &minus; (x + 2)D + 2]y = x<sup>3</sup> by the method based on the factorization of operators.', 10))

# ------------------------------------------------------------------ readings the owner must confirm (scan is small / watermarked)
CONFIRM = [
 ('oct2024', 'Q2(a)', 'powers read as sin^5 x and tan^5(x/2) (tiny superscripts; could be 3)'),
 ('oct2024', 'Q2(b)', 'numerator hidden by the watermark; read as sin x'),
 ('oct2024', 'Q3(a)', 'printed as (1+1/n)(1+2/n)^(1/n)(1+3/n)^(1/n)...(1+n/n)^(1/n); the first factor has no power in the scan'),
 ('oct2024', 'Q4(a)', 'y = x^2 (superscript tiny; could be x^3)'),
 ('oct2024', 'Q6(a)', 'right side read as x^2 + 4x (the sign is blurred; could be x^2 - 4x)'),
]
