"""Tiny pencil-style SVG toolkit for exam answer figures (black line art, labelled, like a script drawing)."""
import math


def fmt(v):
    t = str(int(round(v))) if abs(v - round(v)) < 1e-9 else f'{v:g}'
    return t.replace('-', '\u2212')


class Fig:
    def __init__(self, w=420, h=300, xr=(-1, 1), yr=(-1, 1), m=(34, 22, 22, 22), equal=False):
        self.w, self.h = w, h
        self.ml, self.mt, self.mr, self.mb = m
        self.xr, self.yr = xr, yr
        sx = (w - self.ml - self.mr) / (xr[1] - xr[0])
        sy = (h - self.mt - self.mb) / (yr[1] - yr[0])
        if equal:
            sx = sy = min(sx, sy)
        self.sx, self.sy = sx, sy
        self.out = []
        self.clipn = 0

    def X(self, x): return self.ml + (x - self.xr[0]) * self.sx
    def Y(self, y): return self.h - self.mb - (y - self.yr[0]) * self.sy
    def P(self, p): return f'{self.X(p[0]):.1f},{self.Y(p[1]):.1f}'
    def add(self, s): self.out.append(s)

    def line(self, a, b, dash=False, w=1.3, arrow=False, col='#111'):
        d = ' stroke-dasharray="5 4"' if dash else ''
        self.add(f'<line x1="{self.X(a[0]):.1f}" y1="{self.Y(a[1]):.1f}" x2="{self.X(b[0]):.1f}" y2="{self.Y(b[1]):.1f}" stroke="{col}" stroke-width="{w}"{d}/>')
        if arrow:
            self.head(a, b, col)

    def head(self, a, b, col='#111', size=8):
        x1, y1, x2, y2 = self.X(a[0]), self.Y(a[1]), self.X(b[0]), self.Y(b[1])
        t = math.atan2(y2 - y1, x2 - x1)
        p1 = (x2 - size * math.cos(t - .38), y2 - size * math.sin(t - .38))
        p2 = (x2 - size * math.cos(t + .38), y2 - size * math.sin(t + .38))
        self.add(f'<path d="M{x2:.1f},{y2:.1f} L{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f} Z" fill="{col}" stroke="{col}" stroke-width="1"/>')

    def axes(self, xl='x', yl='y', x0=None, y0=0, xt=(), yt=(), xarrow=True, yarrow=True, origin='O', ticklab=True, xlab_dy=15):
        x0 = 0 if x0 is None else x0
        a = (self.xr[0] + .02 * (self.xr[1] - self.xr[0]), y0)
        b = (self.xr[1], y0)
        self.line(a, b, arrow=xarrow)
        if yarrow is not None:
            self.line((x0, self.yr[0] + .02 * (self.yr[1] - self.yr[0])), (x0, self.yr[1]), arrow=yarrow)
        self.text((self.xr[1], y0), xl, dx=-2, dy=-8, it=True, anchor='end')
        if yarrow is not None:
            self.text((x0, self.yr[1]), yl, dx=9, dy=8, it=True)
        for v in xt:
            self.add(f'<line x1="{self.X(v):.1f}" y1="{self.Y(y0)-3:.1f}" x2="{self.X(v):.1f}" y2="{self.Y(y0)+3:.1f}" stroke="#111" stroke-width="1"/>')
            if ticklab:
                self.text((v, y0), fmt(v), dy=xlab_dy, anchor='middle', size=11)
        for v in yt:
            self.add(f'<line x1="{self.X(x0)-3:.1f}" y1="{self.Y(v):.1f}" x2="{self.X(x0)+3:.1f}" y2="{self.Y(v):.1f}" stroke="#111" stroke-width="1"/>')
            if ticklab:
                self.text((x0, v), fmt(v), dx=-9, dy=4, anchor='end', size=11)
        if origin:
            self.text((x0, y0), origin, dx=-8, dy=14, it=True, anchor='end')

    def text(self, p, s, dx=0, dy=0, anchor='start', it=False, size=13, bold=False):
        st = ' font-style="italic"' if it else ''
        bd = ' font-weight="bold"' if bold else ''
        self.add(f'<text x="{self.X(p[0])+dx:.1f}" y="{self.Y(p[1])+dy:.1f}" text-anchor="{anchor}" font-family="Times New Roman,Georgia,serif" font-size="{size}"{st}{bd} fill="#111" stroke="none">{s}</text>')

    def dot(self, p, op=False, r=3.4):
        f = '#fff' if op else '#111'
        self.add(f'<circle cx="{self.X(p[0]):.1f}" cy="{self.Y(p[1]):.1f}" r="{r}" fill="{f}" stroke="#111" stroke-width="1.3"/>')

    def curve(self, f, a, b, n=240, w=1.7, ymin=None, ymax=None, dash=False, col='#111'):
        segs, cur = [], []
        for i in range(n + 1):
            x = a + (b - a) * i / n
            try:
                y = f(x)
            except Exception:
                y = None
            if y is None or isinstance(y, complex) or (ymin is not None and y < ymin) or (ymax is not None and y > ymax) or abs(y) > 1e9:
                if len(cur) > 1:
                    segs.append(cur)
                cur = []
            else:
                cur.append((x, y))
        if len(cur) > 1:
            segs.append(cur)
        d = ' stroke-dasharray="5 4"' if dash else ''
        for s in segs:
            self.add(f'<polyline points="{" ".join(self.P(p) for p in s)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"{d}/>')

    def param(self, fx, fy, t0, t1, n=300, w=1.7, dash=False):
        pts = [(fx(t0 + (t1 - t0) * i / n), fy(t0 + (t1 - t0) * i / n)) for i in range(n + 1)]
        d = ' stroke-dasharray="5 4"' if dash else ''
        self.add(f'<polyline points="{" ".join(self.P(p) for p in pts)}" fill="none" stroke="#111" stroke-width="{w}" stroke-linejoin="round"{d}/>')

    def poly(self, pts, close=False, w=1.5, fill='none', dash=False):
        d = ' stroke-dasharray="5 4"' if dash else ''
        tag = 'polygon' if close else 'polyline'
        self.add(f'<{tag} points="{" ".join(self.P(p) for p in pts)}" fill="{fill}" stroke="#111" stroke-width="{w}" stroke-linejoin="round"{d}/>')

    def circle(self, c, r, w=1.5, dash=False):
        d = ' stroke-dasharray="5 4"' if dash else ''
        self.add(f'<ellipse cx="{self.X(c[0]):.1f}" cy="{self.Y(c[1]):.1f}" rx="{r*self.sx:.1f}" ry="{r*self.sy:.1f}" fill="none" stroke="#111" stroke-width="{w}"{d}/>')

    def arc(self, c, r, a0, a1, w=1.2, n=40):
        pts = [(c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
        self.poly(pts, w=w)

    def rightangle(self, p, u, v, s=0.25):
        a = (p[0] + u[0] * s, p[1] + u[1] * s)
        c = (p[0] + v[0] * s, p[1] + v[1] * s)
        b = (a[0] + v[0] * s, a[1] + v[1] * s)
        self.poly([a, b, c], w=1)

    def clip_begin(self, x0, y0, x1, y1):
        self.clipn += 1
        self._cid = f'c{id(self)%99999}_{self.clipn}'
        self.add(f'<clipPath id="{self._cid}"><rect x="{self.X(x0):.1f}" y="{self.Y(y1):.1f}" width="{(x1-x0)*self.sx:.1f}" height="{(y1-y0)*self.sy:.1f}"/></clipPath><g clip-path="url(#{self._cid})">')

    def clip_end(self): self.add('</g>')

    def svg(self):
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img">' + ''.join(self.out) + '</svg>'


class Fig3(Fig):
    """Oblique 3-D drawing: x to the right, y up, z toward the viewer (down-left). Coordinates are model units."""
    def __init__(self, w=420, h=320, xr=(-2, 6), yr=(-2, 6), k=0.42, ang=225, **kw):
        super().__init__(w, h, xr, yr, **kw)
        self.k = k
        self.ang = math.radians(ang)

    def q(self, p):
        x, y, z = p
        return (x + self.k * z * math.cos(self.ang), y + self.k * z * math.sin(self.ang))

    def l3(self, a, b, **kw): self.line(self.q(a), self.q(b), **kw)
    def d3(self, p, **kw): self.dot(self.q(p), **kw)
    def t3(self, p, s, **kw): self.text(self.q(p), s, **kw)
    def poly3(self, pts, **kw): self.poly([self.q(p) for p in pts], **kw)

    def axes3(self, L=(5, 5, 5), labels='xyz'):
        for i, v in enumerate(L):
            e = [0, 0, 0]
            e[i] = v
            self.l3((0, 0, 0), tuple(e), arrow=True)
            self.t3(tuple(e), labels[i], dx=8, dy=-4, it=True)
        self.t3((0, 0, 0), 'O', dx=-12, dy=12, it=True)


def fit3(pts, w=440, h=340, pad=0.9, k=0.42, ang=225):
    """Fig3 whose window fits all given 3-D model points."""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    q = [(x + k * z * ca, y + k * z * sa) for x, y, z in pts]
    xs = [p[0] for p in q]
    ys = [p[1] for p in q]
    return Fig3(w, h, (min(xs) - pad, max(xs) + pad), (min(ys) - pad, max(ys) + pad), k=k, ang=ang, m=(14, 14, 14, 14), equal=True)
