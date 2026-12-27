"""A small SVG plotting kit for the course figures.

Every figure is a self-contained SVG file (its styles are inside it), so it
looks the same in GitHub's Markdown viewer and inlined in a lesson page.
Curves carry the class `dr`; the lesson pages draw those in when a figure
scrolls into view.
"""
from __future__ import annotations

import math
import os

INK, SOFT, FAINT = '#121318', '#33363F', '#5A5D66'
BLUE, BLUE2, AMBER = '#2A3FA6', '#7983C2', '#8F5212'
PAPER, PAPER2, RULE = '#FBFAF6', '#F3EFE4', '#E2DDCF'

STYLE = f"""
.bg{{fill:{PAPER}}}
.ax{{stroke:{FAINT};stroke-width:1.1;fill:none}}
.gr{{stroke:{RULE};stroke-width:1;fill:none}}
.tl{{font:13px Newsreader,Georgia,'Times New Roman',serif;fill:{FAINT}}}
.c1,.c2,.c3,.c4{{fill:none;stroke-width:2.3;stroke-linecap:round;stroke-linejoin:round}}
.c1{{stroke:{BLUE}}} .c2{{stroke:{AMBER}}} .c3{{stroke:{BLUE2}}} .c4{{stroke:{SOFT}}}
.thin{{stroke-width:1.4}} .thick{{stroke-width:3}}
.dash{{stroke-dasharray:6 5}} .dot{{stroke-dasharray:2 4}}
.f1{{fill:{BLUE};fill-opacity:.14;stroke:none}} .f2{{fill:{AMBER};fill-opacity:.17;stroke:none}}
.f1s{{fill:{BLUE};fill-opacity:.14;stroke:{BLUE};stroke-width:1.1}}
.f2s{{fill:{AMBER};fill-opacity:.17;stroke:{AMBER};stroke-width:1.1}}
.p1{{fill:{BLUE}}} .p2{{fill:{AMBER}}} .p4{{fill:{INK}}}
.o1{{fill:{PAPER};stroke:{BLUE};stroke-width:2}} .o2{{fill:{PAPER};stroke:{AMBER};stroke-width:2}}
.lb{{font:italic 16.5px Newsreader,Georgia,'Times New Roman',serif;fill:{INK}}}
.lb.b{{fill:{BLUE}}} .lb.a{{fill:{AMBER}}} .lb.g{{fill:{FAINT}}} .lb.s{{font-size:14px}}
.lb.up{{font-style:normal}}
.halo{{paint-order:stroke;stroke:{PAPER};stroke-width:4px;stroke-linejoin:round}}
""".strip()


def fmt(v: float) -> str:
    s = f'{v:.2f}'.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def num(v) -> str:
    """A tick label: integers without a decimal point, a true minus sign."""
    s = fmt(v)
    return s.replace('-', '\u2212')


class Fig:
    def __init__(self, name, xr, yr, size=(560, 360), margin=(34, 16, 14, 30), equal=False):
        self.name = name
        self.W, self.H = size
        self.ml, self.mr, self.mt, self.mb = margin
        self.x0, self.x1 = xr
        self.y0, self.y1 = yr
        if equal:  # same scale on both axes: widen whichever range is too narrow
            pw, ph = self.W - self.ml - self.mr, self.H - self.mt - self.mb
            sx, sy = pw / (self.x1 - self.x0), ph / (self.y1 - self.y0)
            if sx > sy:
                cx, half = (self.x0 + self.x1) / 2, pw / sy / 2
                self.x0, self.x1 = cx - half, cx + half
            else:
                cy, half = (self.y0 + self.y1) / 2, ph / sx / 2
                self.y0, self.y1 = cy - half, cy + half
        self.back: list[str] = []   # fills, grid
        self.mid: list[str] = []    # axes
        self.front: list[str] = []  # curves, points, labels
        self.uid = name.replace('_', '-')

    # ---- coordinates ------------------------------------------------------
    def X(self, x):
        return self.ml + (x - self.x0) / (self.x1 - self.x0) * (self.W - self.ml - self.mr)

    def Y(self, y):
        return self.H - self.mb - (y - self.y0) / (self.y1 - self.y0) * (self.H - self.mt - self.mb)

    def P(self, x, y):
        return f'{self.X(x):.1f},{self.Y(y):.1f}'

    def path(self, pts):
        """SVG path data for a list of points; None breaks the path."""
        d, pen = [], False
        for p in pts:
            if p is None or p[1] is None or isinstance(p[1], complex) or math.isnan(p[1]) or math.isinf(p[1]):
                pen = False
                continue
            # keep wildly off-canvas points from producing huge coordinates
            y = max(min(p[1], self.y1 + 3 * (self.y1 - self.y0)), self.y0 - 3 * (self.y1 - self.y0))
            d.append(('L' if pen else 'M') + self.P(p[0], y))
            pen = True
        return ' '.join(d)

    # ---- furniture --------------------------------------------------------
    def axes(self, xt=(), yt=(), xl='x', yl='y', xlab=None, ylab=None, arrows=True):
        """Axes through the origin (or along the edges if the origin is off-canvas)."""
        ya = 0 if self.y0 <= 0 <= self.y1 else self.y0
        xa = 0 if self.x0 <= 0 <= self.x1 else self.x0
        m = f' marker-end="url(#ah-{self.uid}-g)"' if arrows else ''
        self.mid.append(f'<path class="ax" d="M{self.P(self.x0, ya)} L{self.P(self.x1, ya)}"{m}/>')
        self.mid.append(f'<path class="ax" d="M{self.P(xa, self.y0)} L{self.P(xa, self.y1)}"{m}/>')
        xlab, ylab = xlab or {}, ylab or {}
        for t in xt:
            px, py = self.X(t), self.Y(ya)
            self.mid.append(f'<path class="ax" d="M{px:.1f},{py - 4:.1f} v8"/>')
            self.mid.append(f'<text class="tl" x="{px:.1f}" y="{py + 19:.1f}" text-anchor="middle">{xlab.get(t, num(t))}</text>')
        for t in yt:
            px, py = self.X(xa), self.Y(t)
            self.mid.append(f'<path class="ax" d="M{px - 4:.1f},{py:.1f} h8"/>')
            self.mid.append(f'<text class="tl" x="{px - 9:.1f}" y="{py + 4.5:.1f}" text-anchor="end">{ylab.get(t, num(t))}</text>')
        if xl:
            self.mid.append(f'<text class="lb s g" x="{self.X(self.x1) - 4:.1f}" y="{self.Y(ya) - 9:.1f}" text-anchor="end">{xl}</text>')
        if yl:
            self.mid.append(f'<text class="lb s g" x="{self.X(xa) + 9:.1f}" y="{self.Y(self.y1) + 12:.1f}">{yl}</text>')
        return self

    # ---- marks ------------------------------------------------------------
    def curve(self, f, a, b, cls='c1', n=400, draw=True):
        pts = []
        for i in range(n + 1):
            x = a + (b - a) * i / n
            try:
                y = f(x)
            except (ValueError, ZeroDivisionError, OverflowError):
                y = None
            if y is not None and not isinstance(y, complex) and not (self.y0 - 2 * (self.y1 - self.y0) <= y <= self.y1 + 2 * (self.y1 - self.y0)):
                pts.append(None)
            else:
                pts.append((x, y))
        return self.poly(pts, cls, draw=draw)

    def param(self, fx, fy, t0, t1, cls='c1', n=400, draw=True, close=False):
        pts = [(fx(t0 + (t1 - t0) * i / n), fy(t0 + (t1 - t0) * i / n)) for i in range(n + 1)]
        return self.poly(pts, cls, draw=draw, close=close)

    def poly(self, pts, cls='c1', draw=False, close=False, layer='front', arrow=None):
        d = self.path(pts) + (' Z' if close else '')
        m = f' marker-end="url(#ah-{self.uid}-{arrow})"' if arrow else ''
        getattr(self, layer).append(f'<path class="{cls}{" dr" if draw else ""}" d="{d}"{m}/>')
        return self

    def line(self, p, q, cls='c4 thin', arrow=None):
        return self.poly([p, q], cls, arrow=arrow)

    def arrow(self, p, q, cls='c1', kind='b'):
        """A vector from p to q with an arrowhead (kind: b blue, a amber, k ink, s soft)."""
        return self.poly([p, q], cls, arrow=kind)

    def area(self, f, g, a, b, cls='f1', n=160):
        """Fill between y = f(x) and y = g(x) on [a, b] (g may be a constant)."""
        gg = g if callable(g) else (lambda x, c=g: c)
        up = [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)]
        lo = [(a + (b - a) * i / n, gg(a + (b - a) * i / n)) for i in range(n, -1, -1)]
        self.back.append(f'<path class="{cls}" d="{self.path(up + lo)} Z"/>')
        return self

    def region(self, pts, cls='f1', layer='back'):
        getattr(self, layer).append(f'<path class="{cls}" d="{self.path(pts)} Z"/>')
        return self

    def rect(self, x, y, w, h, cls='f1s'):
        return self.region([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], cls)

    def pt(self, x, y, cls='p1', r=4.2):
        self.front.append(f'<circle class="{cls}" cx="{self.X(x):.1f}" cy="{self.Y(y):.1f}" r="{r}"/>')
        return self

    def circle(self, x, y, r, cls='c4 thin', n=120, draw=False):
        return self.param(lambda t: x + r * math.cos(t), lambda t: y + r * math.sin(t), 0, 2 * math.pi, cls, n, draw=draw, close=True)

    def arc(self, x, y, r, t0, t1, cls='c4 thin', n=40):
        return self.param(lambda t: x + r * math.cos(t), lambda t: y + r * math.sin(t), t0, t1, cls, n, draw=False)

    def label(self, x, y, text, cls='', anchor='start', dx=0, dy=0, halo=True):
        c = ' '.join(['lb', cls, 'halo' if halo else '']).strip()
        self.front.append(f'<text class="{c}" x="{self.X(x) + dx:.1f}" y="{self.Y(y) + dy:.1f}" text-anchor="{anchor}">{text}</text>')
        return self

    def rightangle(self, p, u, v, s=0.18, cls='c4 thin'):
        """A right-angle mark at p between unit directions u and v (data units, size s)."""
        a = (p[0] + s * u[0], p[1] + s * u[1])
        b = (a[0] + s * v[0], a[1] + s * v[1])
        c = (p[0] + s * v[0], p[1] + s * v[1])
        return self.poly([a, b, c], cls)

    # ---- output -----------------------------------------------------------
    def svg(self, title='') -> str:
        u = self.uid
        heads = ''.join(
            f'<marker id="ah-{u}-{k}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7.5" markerHeight="7.5" orient="auto-start-reverse">'
            f'<path d="M0,1 L9,5 L0,9 Z" fill="{col}"/></marker>'
            for k, col in (('b', BLUE), ('a', AMBER), ('k', INK), ('s', BLUE2), ('g', FAINT)))
        clip = (f'<clipPath id="cl-{u}"><rect x="{self.ml - 6}" y="{self.mt - 6}" '
                f'width="{self.W - self.ml - self.mr + 12}" height="{self.H - self.mt - self.mb + 12}"/></clipPath>')
        t = f'<title>{title}</title>' if title else ''
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.W} {self.H}" width="{self.W}" height="{self.H}" '
                f'role="img" class="cfig" data-fig="{self.name}">{t}<defs><style>{STYLE}</style>{heads}{clip}</defs>'
                f'<rect class="bg" width="{self.W}" height="{self.H}" rx="4"/>'
                f'<g clip-path="url(#cl-{u})">{"".join(self.back)}</g>{"".join(self.mid)}'
                f'<g clip-path="url(#cl-{u})">{"".join(c for c in self.front if "<path" in c)}</g>'
                f'{"".join(c for c in self.front if "<path" not in c)}</svg>\n')

    def save(self, outdir, title=''):
        os.makedirs(outdir, exist_ok=True)
        with open(os.path.join(outdir, self.name + '.svg'), 'w', encoding='utf-8') as fh:
            fh.write(self.svg(title))
        return self
