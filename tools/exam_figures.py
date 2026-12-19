"""Exam-style figures for the answer-script PDFs. FIG[(subject, lesson_folder)] = [(svg, caption), ...]
Every figure is plain black line art with labels and values, as it should be drawn in the answer script."""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from figlib import Fig, Fig3, fmt, fit3

FIG = {}
S = math.sqrt


def reg(sub, folder, *figs):
    FIG.setdefault((sub, folder), []).extend(figs)


ad = lambda a, b: tuple(x + y for x, y in zip(a, b))
sc = lambda v, s: tuple(x * s for x in v)
midp = lambda a, b: tuple((x + y) / 2 for x, y in zip(a, b))

# ---------- Graphs of piecewise / jump functions ----------
def f_sign():
    f = Fig(380, 260, (-3.3, 3.3), (-2.2, 2.2), m=(20, 14, 20, 20))
    f.axes(xt=(-2, -1, 1, 2), yt=())
    f.text((0, 1), '1', dx=-9, dy=4, anchor='end', size=11)
    f.text((0, -1), '\u22121', dx=9, dy=4, size=11)
    f.line((-3, -1), (0, -1), w=2); f.line((0, 1), (3, 1), w=2)
    f.dot((0, 1), op=True); f.dot((0, -1), op=True)
    f.text((1.5, 1), 'y = 1', dy=-8, it=True); f.text((-2.5, -1), 'y = \u22121', dy=20, it=True)
    return f.svg(), 'Graph of f(x) = |x| / x  (open circles: the points are missing)'
reg('math1', 'continuity-sign', f_sign())


def f_a24():
    f = Fig(400, 300, (-0.6, 3.2), (-5, 14), m=(30, 14, 16, 18))
    f.axes(xt=(1, 2, 3), yt=(-4, 1, 10), origin='O')
    f.line((0, -4), (1, 1), w=2); f.curve(lambda x: 4 * x * x - 3 * x, 1, 2, w=2); f.line((2, 10), (3, 13), w=2)
    f.dot((0, -4), op=True); f.dot((1, 1)); f.dot((2, 10))
    f.line((2, 0), (2, 10), dash=True, w=1); f.line((0, 10), (2, 10), dash=True, w=1); f.line((1, 0), (1, 1), dash=True, w=1)
    f.text((0, -4), '(0, \u22124)', dx=6, dy=14, size=11); f.text((1, 1), '(1, 1)', dx=6, dy=14, size=11)
    f.text((2, 10), '(2, 10)', dx=-8, dy=-8, size=11, anchor='end'); f.text((0.35, -1.5), 'y = 5x \u2212 4', dx=-34, dy=-14, it=True, size=11)
    f.text((1.5, 3), 'y = 4x\u00b2 \u2212 3x', dx=14, dy=20, it=True, size=11); f.text((2.6, 11.2), 'y = 3x + 4', dx=-4, dy=18, it=True, size=11)
    return f.svg(), 'Graph of f(x): corner at x = 2 (continuous, not differentiable)'
reg('math1', 'a24-continuity-three-pieces', f_a24())


def f_o24c():
    f = Fig(400, 300, (-0.5, 2.5), (-3, 18), m=(30, 14, 16, 18))
    f.axes(xt=(1, 2), yt=(-1, 4, 16), origin='')
    f.text((0, 0), 'O', dx=9, dy=14, it=True)
    f.line((0, -1), (1, 4), w=2); f.curve(lambda x: 4 * x * x, 1, 2, w=2)
    f.dot((0, -1), op=True); f.dot((1, 4)); f.dot((2, 16))
    f.line((1, 0), (1, 4), dash=True, w=1); f.line((0, 4), (1, 4), dash=True, w=1); f.line((2, 0), (2, 16), dash=True, w=1)
    f.text((1, 4), '(1, 4)', dx=8, dy=-8, size=11); f.text((2, 16), '(2, 16)', dx=-6, dy=14, size=11, anchor='end')
    f.text((0.3, 2.2), 'y = 5x \u2212 1', dx=-44, dy=-6, it=True, size=11); f.text((1.5, 9), 'y = 4x\u00b2', dx=-60, dy=0, it=True, size=11)
    return f.svg(), 'Graph of f(x): corner at x = 1 (continuous, not differentiable)'
reg('math1', 'o24-continuity-joint', f_o24c())


def f_rolle():
    f = Fig(400, 250, (-0.5, 2.7), (-0.4, 2.7), m=(30, 14, 16, 18))
    f.axes(xt=(1, 2), yt=(1, 2))
    f.curve(lambda x: x * x + 1, 0, 1, w=2); f.line((1, 2), (2, 1), w=2)
    for p in [(0, 1), (1, 2), (2, 1)]:
        f.dot(p)
    f.line((0, 1), (2, 1), dash=True, w=1); f.line((1, 0), (1, 2), dash=True, w=1)
    f.text((0, 1), '(0, 1)', dx=-4, dy=-9, size=11); f.text((1, 2), '(1, 2)', dx=-8, dy=-9, size=11, anchor='end'); f.text((2, 1), '(2, 1)', dx=6, dy=-8, size=11)
    f.text((0.45, 1.2), 'y = x\u00b2 + 1', dx=-44, dy=-18, it=True, size=11); f.text((1.55, 1.55), 'y = 3 \u2212 x', dx=10, dy=-6, it=True, size=11)
    return f.svg(), 'Graph of f(x): f(0) = f(2) = 1, with a corner at x = 1'
reg('math1', 'rolle-piecewise', f_rolle())


def f_rolle2():
    g = lambda x: x * (x + 3) * math.exp(-x / 2)
    f = Fig(400, 260, (-3.8, 0.8), (-6.4, 1.8), m=(28, 14, 16, 18))
    f.axes(xt=(-3, -2, -1), yt=(), xlab_dy=-8, origin='')
    f.text((0, 0), 'O', dx=9, dy=15, it=True)
    f.curve(g, -3, 0, w=2)
    f.dot((-3, 0)); f.dot((0, 0)); f.dot((-2, g(-2)))
    f.line((-3, g(-2)), (-1, g(-2)), dash=True, w=1.2); f.line((-2, 0), (-2, g(-2)), dash=True, w=1)
    f.text((-2, g(-2)), 'P', dy=-9, it=True, anchor='middle'); f.text((-2, g(-2)), 'tangent \u2225 x-axis', dx=8, dy=18, size=11, it=True)
    f.text((-2, 0), 'c = \u22122', dx=6, dy=26, size=11)
    return f.svg(), 'y = x(x + 3)e<sup>\u2212x/2</sup> on [\u22123, 0]: f(\u22123) = f(0) = 0, horizontal tangent at c = \u22122'
reg('math1', 'o24-rolle-exp', f_rolle2())


def f_mm():
    g = lambda x: x ** 3 - 3 * x * x + x - 2
    x1, x2 = 1 - S(6) / 3, 1 + S(6) / 3
    f = Fig(400, 300, (-0.8, 3), (-7, 1.5), m=(30, 14, 16, 18))
    f.axes(xt=(1, 2), yt=(-3,), origin='O')
    f.curve(g, -0.7, 2.95, w=2)
    f.dot((x1, g(x1))); f.dot((x2, g(x2))); f.dot((1, -3))
    f.text((x1, g(x1)), 'Max', dx=-4, dy=-9, anchor='end', size=11, bold=True); f.text((x2, g(x2)), 'Min', dx=6, dy=16, size=11, bold=True)
    f.text((1, -3), 'Point of inflection (1, \u22123)', dx=8, dy=0, size=11)
    f.line((x1, 0), (x1, g(x1)), dash=True, w=1); f.line((x2, 0), (x2, g(x2)), dash=True, w=1)
    f.text((x1, 0), '0.184', dy=-8, anchor='middle', size=10); f.text((x2, 0), '1.816', dy=-8, anchor='middle', size=10)
    f.text((0.2, -5), 'concave down', dx=-30, dy=0, size=11, it=True); f.text((2, -1), 'concave up', dx=4, dy=-6, size=11, it=True)
    return f.svg(), 'y = x\u00b3 \u2212 3x\u00b2 + x \u2212 2: maximum \u2248 \u22121.911, minimum \u2248 \u22124.089'
reg('math1', 'o24-max-min-cubic', f_mm())


# ---------- tangent / normal ----------
def f_tn():
    g = lambda x: (x - 7) / ((x - 2) * (x - 3))
    f = Fig(450, 290, (-1.2, 9.6), (-3.2, 3.4), m=(24, 14, 14, 18))
    f.axes(xt=(2, 3, 7), yt=(), origin='O', x0=0)
    f.clip_begin(-1.2, -3.2, 9.6, 3.2)
    for a_, b_ in [(-1.2, 1.93), (2.07, 2.93), (3.07, 9.6)]:
        f.curve(g, a_, b_, w=2, ymin=-3.3, ymax=3.3, n=800)
    f.line((3.0, (3.0 - 7) / 20), (9.6, (9.6 - 7) / 20), w=1.2, dash=True)
    f.line((7 - 3.1 / 20, -3.1), (7 + 3.1 / 20, 3.1), w=1.2, dash=True)
    f.clip_end()
    f.line((2, -3.2), (2, 3.2), dash=True, w=0.8); f.line((3, -3.2), (3, 3.2), dash=True, w=0.8)
    f.dot((7, 0)); f.text((7, 0), 'P(7, 0)', dx=8, dy=16, size=11)
    f.text((9.6, 0), 'tangent', dx=-60, dy=-12, size=11, it=True); f.text((7, 3.2), 'normal', dx=8, dy=12, size=11, it=True)
    return f.svg(), 'Sketch of y(x \u2212 2)(x \u2212 3) \u2212 x + 7 = 0 (dotted lines x = 2, x = 3 are asymptotes), with the tangent and normal at P(7, 0); not to scale'
reg('math1', 'tangent-normal-curve', f_tn())


# ---------- astroid and cardioid ----------
def f_astroid():
    a = 4.0
    t = math.radians(38)
    f = Fig(360, 360, (-5.2, 5.4), (-5.2, 5.4), m=(14, 14, 14, 14), equal=True)
    f.axes(xt=(), yt=(), origin='O', xl='x', yl='y', x0=0)
    f.param(lambda t: a * math.cos(t) ** 3, lambda t: a * math.sin(t) ** 3, 0, 2 * math.pi, w=2)
    P = (a * math.cos(t) ** 3, a * math.sin(t) ** 3)
    d = (math.cos(t), -math.sin(t))
    A = (P[0] - 3.2 * d[0], P[1] - 3.2 * d[1]); B = (P[0] + 3.0 * d[0], P[1] + 3.0 * d[1])
    f.line(A, B, w=1.3)
    p = a * math.sin(t) * math.cos(t)
    F = (p * math.sin(t), p * math.cos(t))
    f.line((0, 0), F, w=1.3); f.line((0, 0), P, dash=True, w=1.3)
    f.dot(P); f.rightangle(F, (-math.sin(t), -math.cos(t)), (-d[0], -d[1]), s=0.35)
    f.text(P, 'P(x, y)', dx=8, dy=-6, size=12, it=True); f.text(F, 'p', dx=-14, dy=10, it=True, size=12)
    f.text((P[0] / 2, P[1] / 2), 'r', dx=10, dy=-2, it=True, size=12)
    f.text((a, 0), 'a', dx=-4, dy=-8, it=True, size=12, anchor='end'); f.text((0, a), 'a', dx=-12, dy=12, it=True, size=12)
    f.text(B, 'tangent', dx=-6, dy=16, size=11, it=True)
    return f.svg(), 'Astroid x<sup>2/3</sup> + y<sup>2/3</sup> = a<sup>2/3</sup>: tangent at P, perpendicular p from O, and radius vector r'
reg('math1', 'astroid-pedal', f_astroid())


def f_card():
    a = 2.0
    th = math.radians(115)
    r = lambda t: a * (1 - math.cos(t))
    f = Fig(400, 330, (-4.8, 1.4), (-2.9, 2.9), m=(14, 14, 14, 14), equal=True)
    f.axes(xt=(), yt=(), origin='', xl='', yl='', x0=0, xarrow=True, yarrow=None)
    f.text((0, 0), 'O', dx=-14, dy=16, it=True, size=13); f.text((1.4, 0), 'initial line', dx=0, dy=16, size=11, it=True, anchor='end')
    f.param(lambda t: r(t) * math.cos(t), lambda t: r(t) * math.sin(t), 0, 2 * math.pi, w=2)
    P = (r(th) * math.cos(th), r(th) * math.sin(th))
    f.line((0, 0), P, w=1.3); f.dot(P); f.text(P, 'P(r, \u03b8)', dx=-4, dy=-9, anchor='end', it=True, size=12)
    f.arc((0, 0), 0.55, 0, 115, w=1.2); f.text((0.35, 0.45), '\u03b8', dx=4, dy=-2, it=True, size=12)
    f.text((P[0] / 2, P[1] / 2), 'r', dx=-10, dy=2, it=True, size=12)
    f.text((-4, 0), '2a', dx=0, dy=16, it=True, size=11, anchor='middle'); f.dot((-4, 0), r=2)
    return f.svg(), 'Cardioid r = a(1 \u2212 cos \u03b8)'
reg('math1', 'o24-cardioid-curvature', f_card())


# ---------- orthogonal conics ----------
def f_orth():
    f = Fig(470, 300, (-6.6, 8.2), (-4.2, 4.2), m=(14, 14, 14, 14), equal=True)
    f.axes(xt=(), yt=(), origin='O', x0=0)
    f.param(lambda t: 5 * math.cos(t), lambda t: 3 * math.sin(t), 0, 2 * math.pi, w=1.8)
    for sg in (1, -1):
        f.param(lambda t, s=sg: s * S(10) * math.cosh(t), lambda t: S(6) * math.sinh(t), -1.5, 1.5, w=1.8, n=100)
    P = (S(15.625), S(3.375))
    m1 = -(9 * P[0]) / (25 * P[1]); m2 = (6 * P[0]) / (10 * P[1])

    def seg(m, L=1.9):
        n = S(1 + m * m)
        return (P[0] - L / n, P[1] - L * m / n), (P[0] + L / n, P[1] + L * m / n)
    f.line(*seg(m1), w=1.2, dash=True); f.line(*seg(m2), w=1.2, dash=True)
    f.dot(P); f.text(P, 'P(x\u2081, y\u2081)', dx=-16, dy=-10, it=True, size=12, anchor='end')
    f.dot((4, 0), r=2.5); f.dot((-4, 0), r=2.5)
    f.text((4, 0), 'F', dx=2, dy=14, it=True, size=11); f.text((-4, 0), "F\u2032", dx=-12, dy=14, it=True, size=11)
    f.text((0, 3), 'ax\u00b2 + by\u00b2 = 1', dx=-8, dy=-6, size=11, it=True, anchor='end')
    f.text((6.0, -3.4), 'a\u2081x\u00b2 + b\u2081y\u00b2 = 1', dx=0, dy=0, size=11, it=True)
    return f.svg(), 'Two confocal conics (ellipse and hyperbola) cutting at right angles at P; dashed lines are the two tangents'
reg('math1', 'o24-orthogonal-conics', f_orth())


# ---------- asymptotes ----------
def f_as1():
    f = Fig(470, 290, (-4.2, 4.2), (-3.4, 3.4), m=(14, 22, 118, 14), equal=True)
    f.axes(xt=(), yt=(), origin='O', x0=0)
    f.clip_begin(-4.2, -3.4, 4.2, 3.4)
    f.line((-4.2, 3.2), (4.2, -5.2), w=1.4); f.line((-4.2, -1.6), (4.2, 2.6), w=1.4); f.line((-4.2, -2.6), (4.2, 1.6), w=1.4)
    f.clip_end()
    f.text((-3.4, 3.4), 'x + y + 1 = 0', dx=-30, dy=-6, size=11, it=True)
    f.text((4.2, 2.6), 'x \u2212 2y + 1 = 0', dx=6, dy=4, size=11, it=True)
    f.text((4.2, 1.6), 'x \u2212 2y \u2212 1 = 0', dx=6, dy=4, size=11, it=True)
    return f.svg(), 'The three asymptotes (straight lines) of the curve'
reg('math1', 'asymptotes-cubic', f_as1())


def f_as2():
    f = Fig(470, 290, (-4.2, 4.2), (-3.4, 3.4), m=(14, 26, 118, 26), equal=True)
    f.axes(xt=(), yt=(), origin='O', x0=0)
    f.clip_begin(-4.2, -3.4, 4.2, 3.4)
    f.line((-4.2, -4.2), (4.2, 4.2), w=1.4); f.line((-4.2, 5.2), (4.2, -3.2), w=1.4); f.line((-4.2, 3.2), (4.2, -5.2), w=1.4)
    f.clip_end()
    f.text((3.4, 3.4), 'y = x', dx=6, dy=2, size=11, it=True)
    f.text((-2.4, 3.4), 'x + y \u2212 1 = 0', dx=-30, dy=-8, size=11, it=True)
    f.text((2.4, -3.4), 'x + y + 1 = 0', dx=-30, dy=16, size=11, it=True)
    return f.svg(), 'The three asymptotes of the curve'
reg('math1', 'o24-asymptotes-cubic', f_as2())


# ---------- optimization wire ----------
def f_wire():
    x = 12 * math.pi / (math.pi + 4)
    A = lambda x: x * x / (4 * math.pi) + (12 - x) ** 2 / 16
    f = Fig(420, 250, (-1, 13.5), (0, 12.8), m=(34, 14, 14, 24))
    f.axes(xt=(0, x, 12), yt=(5.04, 9, 11.46), ticklab=False, origin='', x0=0, xl='x (in)', yl='A')
    f.curve(A, 0, 12, w=2)
    for p in [(0, 9), (x, A(x)), (12, A(12))]:
        f.dot(p)
    f.line((x, 0), (x, A(x)), dash=True, w=1); f.line((0, A(x)), (x, A(x)), dash=True, w=1)
    f.text((0, 9), '9', dx=-10, dy=4, anchor='end', size=11); f.text((0, A(x)), '5.04', dx=-6, dy=4, anchor='end', size=11); f.text((12, A(12)), '11.46', dx=-8, dy=-8, anchor='end', size=11)
    f.text((x, 0), '5.28', dy=14, anchor='middle', size=11); f.text((12, 0), '12', dy=14, anchor='middle', size=11); f.text((0, 0), '0', dy=14, dx=-8, size=11)
    f.text((x, A(x)), 'minimum', dx=8, dy=20, size=11, it=True); f.text((12, A(12)), 'maximum', dx=-8, dy=18, size=11, it=True, anchor='end')
    g = f.svg()
    w2 = Fig(420, 130, (0, 14), (0, 4), m=(10, 8, 10, 8))
    w2.line((0.5, 2.2), (12.5, 2.2), w=3); w2.line((5.28 + .5, 1.7), (5.28 + .5, 2.7), w=1.2)
    w2.line((0.5, 3.1), (5.78, 3.1), w=1.2); w2.text((3.1, 3.1), 'x', dy=-5, it=True, anchor='middle', size=12)
    w2.line((5.78, 3.1), (12.5, 3.1), w=1.2); w2.text((9.1, 3.1), '12 \u2212 x', dy=-5, it=True, anchor='middle', size=12)
    w2.text((3.1, 1.3), 'bent into a circle', anchor='middle', size=11); w2.text((9.1, 1.3), 'bent into a square', anchor='middle', size=11)
    return [(w2.svg(), 'The wire of 12 in is cut at distance x from one end'), (g, 'Total area A = x\u00b2/4\u03c0 + (12 \u2212 x)\u00b2/16 against x')]
for item in f_wire():
    reg('math1', 'optimization-wire', item)


# ---------- vector geometry (2-D sketches) ----------
def f_quad():
    A, B, C, D = (0, 0), (7.0, 0.8), (5.0, 5.8), (-0.4, 3.4)
    mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    P, R, Q, Sx, M, N = mid(A, B), mid(B, C), mid(C, D), mid(D, A), mid(A, C), mid(B, D)
    G = ((A[0] + B[0] + C[0] + D[0]) / 4, (A[1] + B[1] + C[1] + D[1]) / 4)
    f = Fig(420, 330, (-1.6, 8.8), (-1.2, 6.6), m=(10, 10, 10, 10), equal=True)
    f.poly([A, B, C, D], close=True, w=1.8)
    f.line(P, Q, dash=True, w=1.2); f.line(R, Sx, dash=True, w=1.2); f.line(M, N, dash=True, w=1.2)
    f.line(A, C, dash=True, w=0.8); f.line(B, D, dash=True, w=0.8)
    for n, p, dx, dy in [('A', A, -14, 14), ('B', B, 8, 12), ('C', C, 8, -4), ('D', D, -14, -6), ('P', P, 0, 17), ('Q', Q, -2, -9), ('R', R, 9, 4), ('S', Sx, -15, 4), ('M', M, -14, -6), ('N', N, 8, 14)]:
        f.dot(p, r=2.4); f.text(p, n, dx=dx, dy=dy, it=True, size=13)
    f.dot(G, r=3.2); f.text(G, 'G', dx=6, dy=-6, it=True, size=13)
    return f.svg(), 'Quadrilateral ABCD: P, Q, R, S are midpoints of AB, CD, BC, DA; M, N are midpoints of AC, BD; PQ, RS, MN meet at G'
reg('math1', 'midpoints-quadrilateral', f_quad())


def f_alt():
    B, C, A = (0, 0), (7, 0), (2, 5)
    O = (2, 2); D = (2, 0); E = (3.5, 3.5); F = (28 / 29, 70 / 29)
    f = Fig(420, 330, (-1, 8), (-1, 6), m=(10, 10, 10, 10), equal=True)
    f.poly([A, B, C], close=True, w=1.8)
    f.line(A, D, w=1.2, dash=True); f.line(B, E, w=1.2, dash=True); f.line(C, F, w=1.2, dash=True)
    f.line(O, A, w=1.6, arrow=True); f.line(O, B, w=1.6, arrow=True); f.line(O, C, w=1.6, arrow=True)
    f.rightangle(D, (0, 1), (-1, 0), s=0.3); f.rightangle(E, (-1, 1), (1, 1), s=0.25); f.rightangle(F, (0.37, .93), (.93, -.37), s=0.28)
    for n, p, dx, dy in [('A', A, -4, -9), ('B', B, -14, 12), ('C', C, 8, 12), ('D', D, -4, 16), ('E', E, 8, -4), ('F', F, -16, -4)]:
        f.text(p, n, dx=dx, dy=dy, it=True, size=13)
    f.dot(O, r=3.2); f.text(O, 'O', dx=-14, dy=-2, it=True, size=13)
    f.text((2, 3.6), 'a', dx=6, dy=0, it=True, size=12); f.text((1, 1), 'b', dx=-12, dy=-2, it=True, size=12); f.text((4.5, 1), 'c', dx=0, dy=-6, it=True, size=12)
    return f.svg(), 'AD \u22a5 BC and BE \u22a5 CA meet at O; with O as origin, OA = a, OB = b, OC = c'
reg('math1', 'o24-altitudes-concurrent', f_alt())


def f_pl():
    f = Fig(430, 250, (-4.4, 4.6), (-0.6, 2.9), m=(10, 10, 10, 10), equal=True)
    f.line((-4.2, 0), (4.4, 0), w=1.6, arrow=True)
    A = (0, 0); Mf = (-20 / 13, 0); Pp = (-20 / 13, S(445) / 13)
    f.line(A, Pp, w=1.4, dash=True); f.line(Mf, Pp, w=1.8); f.line((0, 0), (2.4, 0), w=2.2, arrow=True)
    f.rightangle(Mf, (1, 0), (0, 1), s=0.22)
    for p in [A, Mf, Pp]:
        f.dot(p, r=3)
    f.text(Pp, 'P(\u22122, 3, 4)', dx=-8, dy=-8, it=True, size=12, anchor='middle'); f.text(A, 'A(\u22121, 3, 2)', dx=4, dy=18, it=True, size=12); f.text(Mf, 'M', dx=-4, dy=18, it=True, size=12, anchor='middle')
    f.text((1.2, 0), 'd = 12i + 3j \u2212 4k', dx=0, dy=-14, it=True, size=12, anchor='middle'); f.text((-1.55, 0.8), 'PM = distance', dx=-8, dy=4, size=11, it=True, anchor='end'); f.text((-0.6, 1.0), 'AP', dx=8, dy=0, size=12, it=True)
    return f.svg(), 'Point P, the line through A with direction d, and the perpendicular PM from P to the line (shown in the plane of P and the line)'
reg('math1', 'point-line-distance', f_pl())


# ---------- vector geometry (3-D sketches, oblique view) ----------
def f_moment():
    A, B, P = (1, 4, -2), (-3, 1, 5), (2, -1, 3)
    F1 = sc((-6, 2, 3), 0.33); F2 = sc((2, -4, 5), 0.33)
    pts = [A, B, P, (0, 0, 0), (4.6, 0, 0), (0, 5.2, 0), (0, 0, 5.4), ad(A, F1), ad(B, F2)]
    f = fit3(pts, 480, 360, pad=1.6)
    f.axes3((4.6, 5.2, 5.4), 'xyz')
    f.l3(P, A, arrow=True, dash=True, w=1.2); f.l3(P, B, arrow=True, dash=True, w=1.2)
    f.l3(A, ad(A, F1), arrow=True, w=2); f.l3(B, ad(B, F2), arrow=True, w=2)
    for n, p, dx, dy in [('A(1, 4, \u22122)', A, 8, -6), ('B(\u22123, 1, 5)', B, -8, 16), ('P(2, \u22121, 3)', P, 10, 14)]:
        f.d3(p); f.t3(p, n, dx=dx, dy=dy, it=True, size=12, anchor='start' if dx > 0 else 'end')
    f.t3(ad(A, F1), 'F\u2081', dx=-14, dy=-4, it=True, size=13); f.t3(ad(B, F2), 'F\u2082', dx=6, dy=14, it=True, size=13)
    f.t3(midp(P, A), 'r\u2081', dx=8, dy=0, it=True, size=12); f.t3(midp(P, B), 'r\u2082', dx=-4, dy=-8, it=True, size=12)
    return f.svg(), 'Forces F\u2081 at A and F\u2082 at B; r\u2081 = PA and r\u2082 = PB are drawn from the moment centre P'
reg('math1', 'vectors-moment', f_moment())


def f_torque():
    P, Q, A = (2, 0, -1), (4, 3, 1), (1, -2, 3)
    d = (2, 3, 2)
    ext0 = tuple(P[i] - 0.8 * d[i] for i in range(3)); ext1 = tuple(Q[i] + 0.7 * d[i] for i in range(3))
    F = sc((1, 1, 1), 1.2); tau = sc((-6, 5, 1), 0.3)
    pts = [P, Q, A, ext0, ext1, ad(A, F), ad(P, tau), (0, 0, 0), (5, 0, 0), (0, 5, 0), (0, 0, 4)]
    f = fit3(pts, 480, 370, pad=1.4, k=0.55, ang=205)
    f.axes3((5, 5, 4), 'xyz')
    f.l3(ext0, ext1, w=2, arrow=True); f.l3(P, A, dash=True, arrow=True, w=1.2)
    f.l3(A, ad(A, F), arrow=True, w=2); f.l3(P, ad(P, tau), arrow=True, w=1.6)
    for n, p, dx, dy in [('P(2, 0, \u22121)', P, 10, 16), ('Q(4, 3, 1)', Q, 8, 4), ('A(1, \u22122, 3)', A, -8, 14)]:
        f.d3(p); f.t3(p, n, dx=dx, dy=dy, it=True, size=12, anchor='start' if dx > 0 else 'end')
    f.t3(ad(A, F), 'F', dx=8, dy=-2, it=True, size=13); f.t3(ad(P, tau), '\u03c4 = r \u00d7 F', dx=-6, dy=-6, it=True, size=12, anchor='end')
    f.t3(midp(P, A), 'r', dx=-10, dy=8, it=True, size=12); f.t3(ext1, 'line PQ', dx=6, dy=0, size=12, it=True)
    return f.svg(), 'Force F at A; r = PA; torque \u03c4 = r \u00d7 F about P; the required component is \u03c4 \u00b7 n along the line PQ'
reg('math1', 'vectors-torque-axis', f_torque())


def f_three():
    B, A = (1, -2, 0), (0, 1, 2)
    Fs = [(1, 2, -3), (2, 3, 4), (-1, -1, 1)]; R = (2, 4, 2); k = 0.6
    pts = [A, B, (0, 0, 0), (3, 0, 0), (0, 3.5, 0), (0, 0, 3.5)] + [ad(A, sc(F, k)) for F in Fs] + [ad(A, sc(R, k))]
    f = fit3(pts, 460, 360, pad=1.3, k=0.55, ang=205)
    f.axes3((3, 3.5, 3.5), 'xyz')
    for i, F in enumerate(Fs):
        f.l3(A, ad(A, sc(F, k)), arrow=True, w=1.6); f.t3(ad(A, sc(F, k)), 'F' + '\u2081\u2082\u2083'[i], dx=6, dy=-3, it=True, size=12)
    f.l3(A, ad(A, sc(R, k)), arrow=True, w=2.2, dash=True); f.t3(ad(A, sc(R, k)), 'F = F\u2081 + F\u2082 + F\u2083', dx=8, dy=-8, it=True, size=11)
    f.l3(B, A, arrow=True, w=1.2, dash=True); f.t3(midp(B, A), 'r', dx=8, dy=10, it=True, size=12)
    for n, p, dx, dy in [('A(0, 1, 2)', A, -10, -4), ('B(1, \u22122, 0)', B, 10, 12)]:
        f.d3(p); f.t3(p, n, dx=dx, dy=dy, it=True, size=12, anchor='start' if dx > 0 else 'end')
    return f.svg(), 'Three forces acting at A; r = BA is drawn from the moment centre B'
reg('math1', 'o24-moment-three-forces', f_three())


def f_work():
    P, Q = (3, 2, -1), (2, -1, 4)
    F = sc((4, -3, 2), 0.55)
    pts = [P, Q, ad(P, F), (0, 0, 0), (4.5, 0, 0), (0, 3.5, 0), (0, 0, 4.5)]
    f = fit3(pts, 440, 340, pad=0.8)
    f.axes3((4.5, 3.5, 4.5), 'xyz')
    f.l3(P, Q, arrow=True, w=2.2); f.l3(P, ad(P, F), arrow=True, w=1.6, dash=True)
    for n, p, dx, dy in [('P(3, 2, \u22121)', P, 8, -6), ('Q(2, \u22121, 4)', Q, -8, 14)]:
        f.d3(p); f.t3(p, n, dx=dx, dy=dy, it=True, size=12, anchor='start' if dx > 0 else 'end')
    f.t3(ad(P, F), 'F = 4i \u2212 3j + 2k', dx=8, dy=14, it=True, size=11)
    f.t3(midp(P, Q), 'd = PQ', dx=-8, dy=-2, it=True, size=12, anchor='end')
    return f.svg(), 'The object moves from P to Q (displacement d = PQ) under the constant force F; W = F \u00b7 d'
reg('math1', 'o24-work-force-path', f_work())


def f_planes():
    f = Fig(440, 330, (-4.4, 5.4), (-1.4, 5.8), m=(10, 10, 10, 10), equal=True)
    f.poly([(0, 0), (0, 4.2), (-3.4, 3.5), (-3.4, -0.7)], close=True, w=1.5)
    f.poly([(0, 0), (0, 4.2), (3.4, 4.9), (3.4, 0.7)], close=True, w=1.5)
    f.poly([(-3.4, 1.2), (1.8, 1.0), (4.4, 2.5), (-0.8, 2.7)], close=True, w=1.8)
    f.line((0, 4.2), (0, 5.4), w=1.8, arrow=True); f.text((0, 5.4), 'N = n\u2081 \u00d7 n\u2082', dx=8, dy=4, it=True, size=12)
    f.line((0, -0.4), (0, 0), w=1.8)
    f.dot((-1.2, 1.9), r=3); f.text((-1.2, 1.9), 'P(\u22121, 3, 2)', dx=-10, dy=22, it=True, size=12, anchor='middle')
    f.text((-2.6, 3.0), 'plane (A)', size=12, it=True, anchor='middle'); f.text((2.5, 3.9), 'plane (B)', size=12, it=True, anchor='middle')
    f.text((3.0, 1.4), 'required plane', dx=12, dy=14, size=12, it=True, anchor='middle'); f.text((0, -0.4), 'line of intersection of (A) and (B)', dx=8, dy=16, size=11, it=True)
    return f.svg(), 'Schematic (not to scale): the required plane is perpendicular to both planes, hence to their line of intersection'
reg('math1', 'plane-perpendicular', f_planes())


# ---------- more geometry sketches ----------
def f_skew():
    f = Fig(450, 320, (-1.2, 9.6), (-0.8, 6.6), m=(10, 10, 10, 10), equal=True)
    f.poly([(0, 0), (6.2, 0), (8, 1.5), (1.8, 1.5)], close=True, w=1.2)
    f.poly([(0.3, 3.4), (6.5, 3.4), (8.3, 4.9), (2.1, 4.9)], close=True, w=1.2)
    f.line((0.5, 0.3), (7.3, 1.2), w=2); f.line((2.0, 4.6), (7.0, 3.6), w=2)
    C1 = (4.0, 0.75); C2 = (4.0, 4.0)
    f.line(C1, C2, w=1.8, arrow=True); f.line(C2, C1, w=1.8, arrow=True)
    P1 = (1.6, 0.48); P2 = (6.0, 3.82)
    f.line(P1, P2, dash=True, w=1.2)
    for p in (P1, P2, C1, C2):
        f.dot(p, r=3)
    f.text(P1, 'P\u2081', dx=-4, dy=16, it=True, size=12, anchor='middle'); f.text(P2, 'P\u2082', dx=8, dy=-4, it=True, size=12)
    f.text(C1, 'C\u2081', dx=8, dy=16, it=True, size=12); f.text(C2, 'C\u2082', dx=8, dy=-6, it=True, size=12)
    f.text((7.3, 1.2), 'L\u2081', dx=6, dy=4, it=True, size=13); f.text((2.0, 4.6), 'L\u2082', dx=-18, dy=-2, it=True, size=13)
    f.text((4.0, 2.4), 'shortest distance C\u2081C\u2082 \u2225 n', dx=-8, dy=4, it=True, size=12, anchor='end')
    f.text((3.0, 2.2), 'P\u2081P\u2082', dx=-6, dy=0, it=True, size=11, anchor='end')
    return f.svg()
reg('math1', 'skew-lines-planes', (f_skew(), 'Skew lines L\u2081, L\u2082 (drawn in two parallel planes); C\u2081C\u2082 is the common perpendicular, along n = d\u2081 \u00d7 d\u2082'))
reg('math1', 'planes-skew-lines', (f_skew(), 'Skew lines (A) and (B): the shortest distance C\u2081C\u2082 is the projection of P\u2081P\u2082 on n = d\u2081 \u00d7 d\u2082'))


def f_tet():
    A, B, C, D = (1.0, 0.6), (5.6, 0.0), (7.6, 2.2), (3.4, 5.0)
    f = Fig(420, 320, (-0.6, 9.0), (-0.9, 5.9), m=(10, 10, 10, 10), equal=True)
    f.poly([A, B, C], close=True, w=1.6); f.line(A, D, w=1.6); f.line(B, D, w=1.6); f.line(C, D, w=1.6)
    f.line(A, C, w=1.2, dash=True)
    f.line(A, B, w=2.2, arrow=True); f.line(A, D, w=2.2, arrow=True); f.line(A, C, w=2.2, arrow=True, dash=True)
    for n, p, dx, dy in [('A(2, \u22121, \u22123)', A, -10, 18), ('B(4, 1, 3)', B, 6, 16), ('C(3, 2, \u22121)', C, 8, 4), ('D(1, 4, 2)', D, 6, -6)]:
        f.dot(p, r=3); f.text(p, n, dx=dx, dy=dy, it=True, size=12, anchor='end' if dx < 0 else 'start')
    f.text((3.3, 0.3), 'AB', dx=0, dy=14, it=True, size=11); f.text((2.2, 2.8), 'AD', dx=-24, dy=0, it=True, size=11); f.text((4.6, 1.6), 'AC', dx=6, dy=-6, it=True, size=11)
    return f.svg(), 'Tetrahedron ABCD; the three edges AB, AC, AD from A give V = 1/6 |AB \u00b7 (AC \u00d7 AD)|'
reg('math1', 'o24-tetrahedron-volume', f_tet())


def f_planes2():
    f = Fig(440, 330, (-4.4, 6.4), (-1.0, 5.8), m=(10, 10, 10, 10), equal=True)
    f.poly([(0, 0), (0, 4.2), (-3.4, 3.5), (-3.4, -0.7)], close=True, w=1.5)
    f.poly([(0, 0), (0, 4.2), (3.4, 4.9), (3.4, 0.7)], close=True, w=1.5)
    f.line((0, -0.5), (0, 5.0), w=2.2, arrow=True); f.text((0, 5.0), 'd = n\u2081 \u00d7 n\u2082', dx=8, dy=4, it=True, size=12)
    f.line((2.6, 1.0), (2.6, 5.6), w=1.8, dash=True, arrow=True)
    f.dot((2.6, 1.0), r=3); f.text((2.6, 1.0), 'P(1, 2, 4)', dx=8, dy=14, it=True, size=12)
    f.text((-2.6, 2.0), 'plane (1)', size=12, it=True, anchor='middle'); f.text((1.6, 1.0), 'plane (2)', dx=-6, dy=-4, size=12, it=True, anchor='middle')
    f.text((2.6, 5.6), 'required line \u2225 d', dx=8, dy=4, it=True, size=12)
    return f.svg(), 'Schematic: the line of intersection of the planes has direction d = n\u2081 \u00d7 n\u2082; the required line through P is parallel to it'
reg('math1', 'o24-line-parallel-to-planes-intersection', f_planes2())


def f_planeline():
    f = Fig(440, 330, (-3.4, 7.2), (-1.0, 5.6), m=(10, 10, 10, 10), equal=True)
    f.poly([(-2.6, 0.0), (4.2, 0.0), (6.4, 1.6), (-0.4, 1.6)], close=True, w=1.7)
    f.line((-1.4, 0.35), (5.2, 1.0), w=2.2); f.text((5.2, 1.0), 'L\u2081', dx=8, dy=4, it=True, size=13)
    f.dot((1.0, 0.68), r=3); f.text((1.0, 0.68), 'P(1, \u22126, \u22121)', dx=-6, dy=18, it=True, size=12)
    f.line((1.0, 0.68), (3.0, 0.88), w=2.2, arrow=True); f.text((3.0, 0.88), 'd\u2081', dx=-2, dy=16, it=True, size=12)
    f.line((-0.4, 3.6), (4.6, 4.3), w=2.0); f.line((1.6, 3.9), (3.4, 4.15), w=2.4, arrow=True)
    f.text((4.6, 4.3), 'L\u2082  (\u2225 plane)', dx=8, dy=4, it=True, size=12); f.text((3.4, 4.15), 'd\u2082', dx=-2, dy=-8, it=True, size=12)
    f.line((1.0, 0.68), (1.0, 3.1), w=2.2, arrow=True); f.text((1.0, 3.1), 'N = d\u2081 \u00d7 d\u2082', dx=10, dy=4, it=True, size=12)
    f.rightangle((1.0, .68), (0, 1), (1, .1), s=0.3)
    f.text((-2.2, 0.8), 'required plane', size=12, it=True)
    return f.svg(), 'The required plane contains L\u2081 and is parallel to L\u2082, so its normal is N = d\u2081 \u00d7 d\u2082'
reg('math1', 'o24-plane-through-line-parallel-line', f_planeline())


def f_unitn():
    f = Fig(420, 330, (-1.6, 8.6), (-1.2, 6.4), m=(10, 10, 10, 10), equal=True)
    f.poly([(-1.0, 0), (6.0, 0), (8.2, 1.8), (1.2, 1.8)], close=True, w=1.2)
    O = (3.0, 0.4); a = (6.2, 1.3); b = (0.4, 1.35)
    f.line(O, a, w=2.2, arrow=True); f.line(O, b, w=2.2, arrow=True); f.line(O, (3.0, 4.2), w=2.2, arrow=True)
    f.arc(O, 0.9, 16, 160, w=1.2)
    f.text(a, 'a', dx=6, dy=4, it=True, size=13, bold=True); f.text(b, 'b', dx=-14, dy=-4, it=True, size=13, bold=True)
    f.text((3.0, 4.2), 'a \u00d7 b', dx=8, dy=4, it=True, size=13); f.text((2.7, 1.5), '\u03b8', it=True, size=13)
    f.text((3.0, 2.6), 'n = \u00b1(a \u00d7 b)/|a \u00d7 b|', dx=10, dy=0, it=True, size=11)
    f.dot(O, r=3); f.text(O, 'O', dx=8, dy=16, it=True, size=12)
    return f.svg(), 'a and b lie in a plane; a \u00d7 b is perpendicular to that plane and \u03b8 is the angle between a and b'
reg('math1', 'o24-plane-unit-normal', f_unitn())


def f_cop():
    f = Fig(420, 300, (-1.2, 8.4), (-2.0, 4.4), m=(10, 10, 10, 10), equal=True)
    O = (0, 0); a = (3.5, -1.8); b = (3.5, 1.8); c = (7.0, 0.0)
    f.poly([O, a, c, b], close=True, w=1.2, dash=True)
    f.line(O, a, w=2.2, arrow=True); f.line(O, b, w=2.2, arrow=True); f.line(O, c, w=2.2, arrow=True)
    f.line(a, b, w=1.6, dash=True); f.line((3.5, 0), (3.5, 1.8), w=2.4, arrow=True)
    f.rightangle((3.5, 0), (-1, 0), (0, 1), s=0.35)
    f.text(a, 'a = 2i + j \u2212 k', dx=-4, dy=18, it=True, size=12, anchor='middle'); f.text(b, 'b = i + j + 2k', dx=-4, dy=-8, it=True, size=12, anchor='middle'); f.text(c, 'c = a + b', dx=8, dy=4, it=True, size=12)
    f.text((3.5, 0.9), 'r', dx=8, it=True, size=12); f.text((3.5, 0), '(a \u2212 b) \u2225 r', dx=6, dy=16, it=True, size=11)
    return f.svg(), 'a, b and c = a + b lie in one plane; r = \u03bb(a \u2212 b) is the direction in the plane perpendicular to c'
reg('math1', 'coplanar-unit-vector', f_cop())


def f_cyc():
    t0 = 2.2
    f = Fig(440, 250, (-0.6, 7.2), (-0.5, 2.7), m=(10, 10, 14, 24), equal=True)
    f.axes(xt=(), yt=(), origin='O', x0=0)
    f.param(lambda t: t - math.sin(t), lambda t: 1 - math.cos(t), 0, 2 * math.pi, w=2)
    P = (t0 - math.sin(t0), 1 - math.cos(t0)); sl = math.sin(t0) / (1 - math.cos(t0))
    f.dot(P, r=3); f.text(P, 'P(x, y)', dx=-8, dy=-10, it=True, size=12, anchor='end')
    f.line((P[0] - 1.1, P[1] - 1.1 * sl), (P[0] + 1.1, P[1] + 1.1 * sl), w=1.3, dash=True)
    f.text((P[0] + 1.1, P[1] + 1.1 * sl), 'tangent, slope cot(t/2)', dx=8, dy=-6, it=True, size=11)
    f.text((math.pi, 2), '(\u03c0a, 2a)', dx=0, dy=-24, it=True, size=11, anchor='middle'); f.text((2 * math.pi, 0), '2\u03c0a', dy=15, it=True, size=11, anchor='middle')
    return f.svg(), 'One arch of the cycloid x = a(t \u2212 sin t), y = a(1 \u2212 cos t)'
reg('math1', 'a24-cycloid-derivative', f_cyc())


if __name__ == '__main__':
    print(len(FIG), 'lessons with figures')
