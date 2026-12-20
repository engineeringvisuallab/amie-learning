"""Small SVG sketches for Math-II answer scripts (drawn from computed points)."""
import math
def fig(xr, yr, curves=(), fills=(), labels=(), w=300, h=230, caption=''):
    (x0, x1), (y0, y1) = xr, yr
    m = 26
    sx = lambda x: m + (x - x0) / (x1 - x0) * (w - 2 * m)
    sy = lambda y: h - m - (y - y0) / (y1 - y0) * (h - 2 * m)
    o = ['<svg viewBox="0 0 %d %d" width="%d" height="%d" style="max-width:100%%;background:#fffef8;border:1px solid #d8cfb8;border-radius:6px" font-family="Times New Roman,serif" font-size="13">' % (w, h, w, h)]
    o.append('<path d="M%.1f %.1fH%.1f M%.1f %.1fV%.1f" stroke="#555" stroke-width="1" fill="none"/>' % (sx(x0), sy(0), sx(x1), sx(0), sy(y0), sy(y1)))
    o.append('<text x="%.1f" y="%.1f">x</text><text x="%.1f" y="%.1f">y</text>' % (sx(x1) - 8, sy(0) + 14, sx(0) + 5, sy(y1) + 10))
    for pts, col in fills:
        o.append('<polygon points="%s" fill="%s" fill-opacity=".35" stroke="none"/>' % (' '.join('%.1f,%.1f' % (sx(a), sy(b)) for a, b in pts), col))
    for pts, col in curves:
        o.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="1.8"/>' % (' '.join('%.1f,%.1f' % (sx(a), sy(b)) for a, b in pts), col))
    for x, y, t in labels:
        o.append('<text x="%.1f" y="%.1f" fill="#222">%s</text>' % (sx(x), sy(y), t))
    o.append('</svg>')
    return '<div class="sf">' + ''.join(o) + ('<div class="cap">%s</div>' % caption if caption else '') + '</div>'
def rng(a, b, n=80): return [a + (b - a) * i / n for i in range(n + 1)]
def tri_fig():   # Oct 2024 Q3(b)
    c1 = [(x, 2 * x - 1) for x in rng(0.2, 2.4)]; c2 = [(x, -2 * x + 3) for x in rng(0.2, 2.4)]
    vl = [(2, -1.5), (2, 3.5)]
    return fig((0, 3), (-2, 4), [(c1, '#0f4c81'), (c2, '#b4531f'), (vl, '#2a7f4f')], [([(1, 1), (2, 3), (2, -1)], '#e29a6b')],
               [(2.25, 3.2, 'y = 2x &minus; 1'), (2.2, -1.2, 'y = &minus;2x + 3'), (2.05, 1.0, 'x = 2'), (0.85, 1.35, '(1, 1)'), (0.05, 3.5, 'Area = 2 sq. unit')], caption='Fig. Region bounded by the three lines')
def par_line_fig():   # Oct 2023 Q3(b)
    par = [(y * y / 4, y) for y in rng(-3, 4.6)]; ln = [(x, 2 * x - 4) for x in rng(0.3, 4.4)]
    reg = [(y * y / 4, y) for y in rng(-2, 4, 60)] + [((y + 4) / 2, y) for y in rng(4, -2, 60)]
    return fig((0, 5.5), (-3, 5), [(par, '#0f4c81'), (ln, '#b4531f')], [(reg, '#e29a6b')],
               [(4.1, 4.3, '(4, 4)'), (1.05, -2.4, '(1, &minus;2)'), (3.1, 3.3, 'y&sup2; = 4x'), (3.8, 1.0, 'y = 2x &minus; 4')], caption='Fig. Region between y&sup2; = 4x and y = 2x &minus; 4 (area = 9)')
def cardioid_fig(a, caption):
    pts = [(a * (1 + math.cos(t)) * math.cos(t), a * (1 + math.cos(t)) * math.sin(t)) for t in rng(0, 2 * math.pi, 120)]
    return fig((-0.6 * a, 2.4 * a), (-1.7 * a, 1.7 * a), [(pts, '#0f4c81')], [(pts, '#e29a6b')],
               [(2 * a * 0.93, 0.12 * a, '(%s, 0)' % ('%g' % (2 * a))), (0.05 * a, -0.2 * a, 'O')], caption=caption)
def parcirc_fig():   # Oct 2023 Q4(a), a = 1
    par = [(x, math.sqrt(x)) for x in rng(0, 2.0, 80)]
    cir = [(1 + math.cos(t), math.sin(t)) for t in rng(0, math.pi, 80)]
    reg = [(x, math.sqrt(x)) for x in rng(0, 1, 40)] + [(1 - math.sin(t), math.cos(t)) for t in rng(0, math.pi / 2, 1)]
    reg = [(x, math.sqrt(2 * x - x * x)) for x in rng(0, 1, 40)] + [(x, math.sqrt(x)) for x in rng(1, 0, 40)]
    return fig((-0.3, 2.4), (-0.3, 1.5), [(par, '#b4531f'), (cir, '#0f4c81')], [(reg, '#e29a6b')],
               [(1.03, 1.05, '(a, a)'), (1.6, 1.05, 'x&sup2; + y&sup2; = 2ax'), (1.45, 1.3, 'y&sup2; = ax')], caption='Fig. Shaded: region between the parabola and the circle, above the x-axis (a = 1)')
