#!/usr/bin/env python3
"""Draw the course figures and place them in the lecture notes.

    python3 tools/make_figures.py            # (re)draw every figure into figures/
    python3 tools/make_figures.py --place    # also insert each figure into its lecture file

A figure is placed once: a lecture file that already refers to it is left alone.
To add a figure, write one more function below, decorated with the file and the
section heading it belongs to, a caption, and a one-line description for
readers who cannot see it.
"""
from __future__ import annotations

import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figlib import Fig  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'figures')
pi, sin, cos, sqrt = math.pi, math.sin, math.cos, math.sqrt

FIGS = []  # (name, [(file, anchor)], caption, title, builder)
L = 'lectures/'
CH1, CH2, CH3 = L + 'ch01_linear_systems_elimination_lu.md', L + 'ch02_vector_spaces_four_subspaces.md', L + 'ch03_orthogonality_projections_least_squares.md'
CH4, CH5, CH6 = L + 'ch04_determinants_linear_transformations.md', L + 'ch05_eigenvalues_diagonalization_markov.md', L + 'ch06_symmetric_matrices_svd.md'


def figure(name, places, caption, title):
    if isinstance(places, tuple):
        places = [places]

    def deco(fn):
        FIGS.append((name, places, caption, title, fn))
        return fn
    return deco


def B(letter: str, sub: str = '') -> str:
    """A vector's name: upright bold, with an optional subscript."""
    return f'<tspan font-style="normal" font-weight="700">{letter}</tspan>{sub}'


# ============================ Chapter 1 ======================================

@figure('la-row-picture', (CH1, '1.1 Row Picture'),
        'The row picture of the system 2x − y = 1, x + y = 5: each equation is a line, and the solution (2, 3) is the point where the lines cross.',
        'Two lines in the plane, 2x minus y equals 1 and x plus y equals 5, crossing at the point (2, 3).')
def _(n):
    F = Fig(n, (-1.6, 6.2), (-1.6, 5.9))
    F.axes(xt=[1, 2, 3, 4, 5], yt=[1, 2, 3, 4, 5], xl='x', yl='y', xlab={5: ''}, ylab={5: ''})   # the amber line crosses at the two 5s
    F.curve(lambda x: 2 * x - 1, -0.25, 3.4, 'c1').curve(lambda x: 5 - x, -0.8, 6.0, 'c2')
    F.line((2, 0), (2, 3), 'c4 thin dash').line((0, 3), (2, 3), 'c4 thin dash')
    F.pt(2, 3, 'p4')
    F.label(2, 3, '(2, 3)', 'up', 'start', dx=12, dy=4)
    F.label(3.1, 5.2, '2x − y = 1', 'b', 'start', dx=10)
    F.label(4.6, 0.4, 'x + y = 5', 'a', 'start', dx=8, dy=-6)
    return F


@figure('la-column-picture', (CH1, '1.1 Row Picture'),
        'The column picture of the same system: the question is which combination of the columns (2, 1) and (−1, 1) produces b = (1, 5). Two of the first plus three of the second does it.',
        'Vectors in the plane: two copies of the column (2, 1) followed by three copies of the column (minus 1, 1) reach the vector b = (1, 5).')
def _(n):
    F = Fig(n, (-3.2, 5.4), (-0.7, 5.8), equal=True)
    F.axes(xt=[-2, -1, 1, 2, 3, 4], yt=[1, 2, 3, 4, 5], xl='', yl='')
    a1, a2, b = (2, 1), (-1, 1), (1, 5)
    F.arrow((0, 0), a2, 'c2 thin', 'a')
    F.arrow((0, 0), a1, 'c1', 'b').arrow(a1, (4, 2), 'c1', 'b')
    for k in range(3):
        F.arrow((4 - k, 2 + k), (3 - k, 3 + k), 'c2', 'a')
    F.arrow((0, 0), b, 'c4 thick', 'k')
    F.label(-0.55, 0.55, B('a', '₂'), 'a', 'end', dx=-8, dy=2)
    F.label(1.0, 0.5, B('a', '₁'), 'b', 'end', dx=-2, dy=-9)
    F.label(3.0, 1.5, B('a', '₁'), 'b', 'end', dx=-2, dy=-9)
    F.label(2.5, 3.5, '3' + B('a', '₂'), 'a', 'start', dx=10, dy=4)
    F.label(0.62, 3.1, B('b') + ' = (1, 5)', '', 'start', dx=12)
    return F


@figure('la-singular-system', (CH1, '1.1 Row Picture'),
        'A singular system. The equations x + 2y = 3 and 2x + 4y = 6 describe the same line, so every point on it is a solution. Change the 6 to 10 and the second line is parallel to the first: the two never meet, and there is no solution.',
        'Two parallel lines in the plane. One is x plus 2y equals 3, which is also 2x plus 4y equals 6; the other is 2x plus 4y equals 10.')
def _(n):
    F = Fig(n, (-1.3, 7.3), (-0.95, 3.45))
    F.axes(xt=[1, 2, 3, 4], yt=[1, 2, 3], xl='x', yl='y', xlab={3: '', 4: ''})   # the blue line crosses at 3; its label starts under 4
    F.curve(lambda x: (3 - x) / 2, -1.1, 3.8, 'c1').curve(lambda x: (5 - x) / 2, -1.1, 4.4, 'c2 dash')
    F.label(3.8, -0.4, 'x + 2y = 3  and  2x + 4y = 6', 'b', 'start', dx=8, dy=4)
    F.label(4.4, 0.3, '2x + 4y = 10', 'a', 'start', dx=8, dy=4)
    return F


@figure('la-lu-shapes', (CH1, '1.3 Matrix Factorization'),
        'The shape of A = LU. Elimination records its multipliers below the diagonal of L, whose diagonal is all ones, and leaves the pivots on the diagonal of U.',
        'Three squares: a full matrix A equals a lower-triangular matrix L, with ones on its diagonal, times an upper-triangular matrix U, with the pivots on its diagonal.')
def _(n):
    F = Fig(n, (0, 16.2), (0, 6), size=(560, 250), margin=(10, 10, 10, 10))
    s = 4.0

    def box(x, y=1.15):
        F.poly([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], 'c4 thin', close=True)

    xa, xl, xu, y = 0.7, 6.4, 11.5, 1.15
    F.region([(xa, y), (xa + s, y), (xa + s, y + s), (xa, y + s)], 'f1')
    F.region([(xl, y + s), (xl, y), (xl + s, y)], 'f1')
    F.region([(xu, y + s), (xu + s, y + s), (xu + s, y)], 'f2')
    for x in (xa, xl, xu):
        box(x)
    F.label(xa + s + 0.65, y + s / 2, '=', 'up', 'middle', dy=7)
    for k in range(3):
        d = 0.67 + 1.33 * k
        F.label(xl + d, y + s - d, '1', 'up s', 'middle', dy=5)
        F.pt(xu + d, y + s - d, 'p2', 4.4)
    F.label(xl + 2.9, y + 2.75, '0', 'up g', 'middle')
    F.label(xu + 1.15, y + 1.0, '0', 'up g', 'middle')
    F.label(xl + 1.15, y + 0.9, 'ℓ<tspan dy="4" font-size="11.5">ij</tspan>', 'b', 'middle')
    F.label(xa + s / 2, y, 'A', '', 'middle', dy=24).label(xl + s / 2, y, 'L', 'b', 'middle', dy=24).label(xu + s / 2, y, 'U', 'a', 'middle', dy=24)
    F.label(xu + s / 2, y + s, 'pivots', 'a s', 'middle', dy=-9)
    F.label(xl + s / 2, y + s, 'multipliers', 'b s', 'middle', dy=-9)
    return F


# ============================ Chapter 2 ======================================

@figure('la-four-subspaces', (CH2, "2.2 Strang's Four"),
        'The four subspaces in one schematic, each drawn as a line. In ℝⁿ the row space and the null space meet at right angles; in ℝᵐ so do the column space and the left null space. A carries the row space onto the column space and sends the null space to zero.',
        'Two panels. On the left, in R n, the row space and null space of A as perpendicular lines; on the right, in R m, the column space and left null space as perpendicular lines. Arrows show A carrying the row space to the column space and the null space to zero.')
def _(n):
    F = Fig(n, (0, 16), (1.3, 9.6), size=(560, 304), margin=(8, 8, 8, 8), equal=True)
    oL, oR = (4.0, 5.3), (12.0, 5.3)
    t = pi / 5

    def ray(o, ang, r):
        return (o[0] + r * cos(ang), o[1] + r * sin(ang))

    for o in (oL, oR):
        F.poly([ray(o, t, -3.3), ray(o, t, 3.3)], 'c1 thick')
        F.poly([ray(o, t + pi / 2, -2.6), ray(o, t + pi / 2, 2.6)], 'c2 thick')
        F.rightangle(o, (cos(t), sin(t)), (cos(t + pi / 2), sin(t + pi / 2)), 0.36)
        F.pt(o[0], o[1], 'p4', 3.6)
    xr, xn = ray(oL, t, 2.2), ray(oL, t + pi / 2, 1.7)
    img = ray(oR, t, 1.9)
    F.pt(*xr, 'p1').pt(*xn, 'p2').pt(*img, 'p1')
    p0, ctl, p2 = (xr[0] + 0.1, xr[1] + 0.3), (9.6, 10.3), (img[0] - 0.12, img[1] + 0.34)     # A: an arc over the top
    arc = [((1 - s) ** 2 * p0[0] + 2 * s * (1 - s) * ctl[0] + s * s * p2[0],
            (1 - s) ** 2 * p0[1] + 2 * s * (1 - s) * ctl[1] + s * s * p2[1]) for s in [k / 40 for k in range(41)]]
    F.poly(arc, 'c3 thin', arrow='s')
    F.poly([(xn[0] + 0.22, xn[1] - 0.1), (8.0, 5.85), (oR[0] - 0.3, oR[1] + 0.06)], 'c4 thin dash', arrow='k')
    F.label(arc[20][0], arc[20][1], 'A', 'b', 'middle', dy=-9)
    F.label(8.0, 5.85, 'A' + B('x', '<tspan dy="3" font-size="11.5">n</tspan>') + '<tspan dy="-3"> = </tspan>' + B('0'), 'g s', 'middle', dy=20)
    F.label(0.7, 8.9, 'ℝⁿ', 'up', 'start').label(15.3, 8.9, 'ℝᵐ', 'up', 'end')
    for o, row, null, dn in ((oL, 'Row(A)', 'Null(A)', 'dim n − r'), (oR, 'Col(A)', 'Null(Aᵀ)', 'dim m − r')):
        a = ray(o, t, -3.3)
        F.label(a[0], a[1], row, 'b up s', 'middle', dx=-2, dy=22).label(a[0], a[1], 'dim r', 'b s', 'middle', dx=-2, dy=40)
        a = ray(o, t + pi / 2, -2.6)
        F.label(a[0], a[1], null, 'a up s', 'middle', dx=6, dy=22).label(a[0], a[1], dn, 'a s', 'middle', dx=6, dy=40)
    return F


@figure('la-complete-solution', (CH2, "2.2 Strang's Four"),
        'The complete solution, here for the single equation x + 2y = 4. The null space is the line through the origin; the solutions form the parallel line through one particular solution. Every solution is that particular solution plus something from the null space.',
        'Two parallel lines: the null space through the origin and the solution set through the particular solution x p. A vector x n from the null space, added to x p, gives another solution.')
def _(n):
    F = Fig(n, (-3.6, 5.2), (-1.5, 3.6), equal=True)
    F.axes(xt=[-2, 2, 4], yt=[2], xl='x', yl='y', ylab={2: ''})
    F.curve(lambda x: -x / 2, -3.4, 3.0, 'c2', draw=True).curve(lambda x: (4 - x) / 2, -2.6, 5.0, 'c1', draw=True)
    xp, xn = (2, 1), (-2, 1)
    F.arrow((0, 0), xp, 'c4', 'k').arrow((0, 0), xn, 'c2 thick', 'a')
    F.arrow(xp, (0, 2), 'c2 dash', 'a')
    F.pt(0, 2, 'p1').pt(2, 1, 'p4', 3.4)
    F.label(1.25, 0.62, B('x', '<tspan dy="3" font-size="11.5">p</tspan>'), '', 'start', dx=4, dy=20)
    F.label(-1.3, 0.65, B('x', '<tspan dy="3" font-size="11.5">n</tspan>'), 'a', 'end', dx=-4, dy=22)
    F.label(0, 2, B('x', '<tspan dy="3" font-size="11.5">p</tspan>') + '<tspan dy="-3"> + </tspan>' + B('x', '<tspan dy="3" font-size="11.5">n</tspan>'), 'b', 'start', dx=10, dy=-10)
    F.label(-2.3, 3.15, 'all solutions of A' + B('x') + ' = ' + B('b'), 'b s', 'start', dx=12, dy=-2)
    F.label(2.4, -1.2, 'Null(A)', 'a up s', 'start', dx=10, dy=4)
    return F


# ============================ Chapter 3 ======================================

@figure('la-line-projection', (CH3, '3.2 Orthogonal Projections'),
        'Projection onto a line. The point of the line through a that is closest to b is p = x̂a, and the error e = b − p is perpendicular to the line. Here a = (4, 2) and b = (1, 3), so x̂ = ½, p = (2, 1) and e = (−1, 2).',
        'A line through the origin along the vector a, a vector b off the line, its projection p on the line, and the error vector e from p to b, at a right angle to the line.')
def _(n):
    F = Fig(n, (-1.5, 5.6), (-0.95, 3.7), equal=True)
    a, b, p = (4.0, 2.0), (1.0, 3.0), (2.0, 1.0)
    F.axes(xt=[1, 2, 3, 4, 5], yt=[1, 2, 3], xl='', yl='')
    F.line((-1.3, -0.65), (5.4, 2.7), 'c4 thin dot')
    F.arrow((0, 0), a, 'c3', 's').arrow((0, 0), p, 'c1 thick', 'b')
    F.arrow((0, 0), b, 'c4', 'k').arrow(p, b, 'c2', 'a')
    s5 = sqrt(5)
    F.rightangle(p, (-2 / s5, -1 / s5), (-1 / s5, 2 / s5), 0.22)
    F.pt(0, 0, 'p4', 3.4)
    F.label(a[0], a[1], B('a') + ' = (4, 2)', 'b', 'start', dx=4, dy=20)
    F.label(b[0], b[1], B('b') + ' = (1, 3)', '', 'start', dx=9, dy=-2)
    F.label(p[0], p[1], B('p') + ' = x̂' + B('a') + ' = (2, 1)', 'b', 'start', dx=2, dy=22)
    F.label(1.5, 2.0, B('e') + ' = ' + B('b') + ' − ' + B('p'), 'a', 'start', dx=12, dy=5)
    return F


@figure('la-projection', (CH3, '3.2 Orthogonal Projections'),
        'Least squares as a projection. The vector b is not in the column space, so the best we can do is its shadow p = Ax̂ there. What is left over, e = b − p, is perpendicular to the whole column space, and that perpendicularity is the normal equations.',
        'A plane representing the column space of A, a vector b rising out of it, its projection p lying in the plane, and the error vector e joining them at a right angle to the plane.')
def _(n):
    F = Fig(n, (0, 10), (0, 5.6), size=(560, 320), margin=(8, 8, 8, 8))
    F.region([(0.5, 0.5), (7.3, 0.5), (9.5, 2.9), (2.7, 2.9)], 'f1s')
    o, p, b = (2.6, 1.35), (6.6, 1.95), (6.6, 4.75)
    F.arrow(o, p, 'c1 thick', 'b').arrow(o, b, 'c4 thick', 'k').arrow(p, b, 'c2 thick', 'a')
    F.poly([(6.25, 1.9), (6.25, 2.25), (6.6, 2.3)], 'c4 thin')
    F.pt(o[0], o[1], 'p4', 3.6)
    F.label(4.4, 3.25, B('b'), '', 'end', dx=-8, dy=-2)
    F.label(4.7, 1.62, B('p') + ' = A' + B('x̂'), 'b', 'middle', dy=22)
    F.label(6.6, 3.4, B('e') + ' = ' + B('b') + ' − ' + B('p'), 'a', 'start', dx=12)
    F.label(8.6, 2.75, 'Col(A)', 'b up s', 'end', dx=-6, dy=-2)
    F.label(o[0], o[1], B('0'), 'g s', 'end', dx=-8, dy=5)
    return F


@figure('la-least-squares-line', (CH3, '3.2 Orthogonal Projections'),
        'Least squares in its everyday form. No line passes through all four points (0, 1), (1, 2), (2, 2), (3, 4); the least-squares line y = 0.9 + 0.9t makes the sum of the squares of the vertical misses as small as it can be.',
        'Four data points and the best-fit line y = 0.9 + 0.9 t, with a vertical segment from each point to the line.')
def _(n):
    F = Fig(n, (-0.7, 4.1), (-0.5, 4.9))
    F.axes(xt=[1, 2, 3], yt=[1, 2, 3, 4], xl='t', yl='y')
    f = lambda t: 0.9 + 0.9 * t
    F.curve(f, -0.5, 3.75, 'c1')
    pts = [(0, 1), (1, 2), (2, 2), (3, 4)]
    for t, y in pts:
        F.line((t, y), (t, f(t)), 'c2 thick')
    for t, y in pts:
        F.pt(t, y, 'p4', 4.6)
    F.label(0, 1, '+0.1', 'a s up', 'end', dx=-9, dy=3).label(1, 2, '+0.2', 'a s up', 'end', dx=-9, dy=2)
    F.label(2, 2.35, '−0.7', 'a s up', 'start', dx=9, dy=4).label(3, 3.8, '+0.4', 'a s up', 'end', dx=-9, dy=1)
    F.label(3.5, f(3.5), 'y = 0.9 + 0.9t', 'b', 'end', dx=-16, dy=-14)
    return F


@figure('la-gram-schmidt', (CH3, '3.3 Gram-Schmidt'),
        'One step of Gram–Schmidt. Subtract from the second vector its projection onto the first: what remains is perpendicular to the first. Dividing each by its length gives the orthonormal pair q₁, q₂.',
        'Two vectors a 1 and a 2. The projection of a 2 onto a 1 is removed, leaving a vector perpendicular to a 1; unit vectors q 1 and q 2 point along a 1 and along that perpendicular.')
def _(n):
    F = Fig(n, (-1.7, 4.3), (-0.6, 3.5), equal=True)
    a1, a2 = (3.0, 1.0), (2.0, 3.0)
    c = (a2[0] * a1[0] + a2[1] * a1[1]) / (a1[0] ** 2 + a1[1] ** 2)
    p = (c * a1[0], c * a1[1])
    w = (a2[0] - p[0], a2[1] - p[1])
    n1, nw = sqrt(a1[0] ** 2 + a1[1] ** 2), sqrt(w[0] ** 2 + w[1] ** 2)
    q1, q2 = (a1[0] / n1, a1[1] / n1), (w[0] / nw, w[1] / nw)
    F.line((-1.2, -0.4), (4.2, 1.4), 'c4 thin dot')
    F.arrow((0, 0), a1, 'c1', 'b').arrow((0, 0), a2, 'c1', 'b')
    F.arrow(p, a2, 'c2 thin dash', 'a').arrow((0, 0), w, 'c2', 'a')
    F.rightangle(p, (-q1[0], -q1[1]), q2, 0.2)
    F.arrow((0, 0), q1, 'c4 thick', 'k').arrow((0, 0), q2, 'c4 thick', 'k')
    F.pt(0, 0, 'p4', 3.4)
    F.label(a1[0], a1[1], B('a', '₁'), 'b', 'start', dx=8, dy=4).label(a2[0], a2[1], B('a', '₂'), 'b', 'start', dx=8, dy=-4)
    F.label(w[0], w[1], B('w', '₂') + ' = ' + B('a', '₂') + ' − (' + B('q', '₁') + 'ᵀ' + B('a', '₂') + ')' + B('q', '₁'), 'a s', 'start', dx=-62, dy=-12)
    F.label(q1[0], q1[1], B('q', '₁'), '', 'middle', dx=-4, dy=20).label(q2[0], q2[1], B('q', '₂'), '', 'end', dx=-9, dy=4)
    return F


# ============================ Chapter 4 ======================================

@figure('la-shear', (CH4, '4.1 Determinants'),
        'Why elimination leaves a determinant alone. Subtracting a multiple of the first row from the second slides the far side of the parallelogram along the direction of the first row. The base and the height do not change, so neither does the area. Here the rows (3, 1) and (1, 2) become (3, 1) and (0, 5/3), and the area is 5 both times.',
        'Two parallelograms on the same base, the vector (3, 1). Their other sides, the vectors (1, 2) and (0, 5/3), end on the same line parallel to the base, so the two parallelograms have the same area.')
def _(n):
    F = Fig(n, (-1.35, 4.75), (-0.5, 3.5), equal=True)
    F.axes(xt=[1, 2, 3, 4], yt=[1, 2, 3], xl='', yl='')
    r1, r2, r2s = (3.0, 1.0), (1.0, 2.0), (0.0, 5.0 / 3.0)
    F.region([(0, 0), r1, (r1[0] + r2[0], r1[1] + r2[1]), r2], 'f1')
    F.line((-0.75, 5 / 3 - 0.25), (4.45, 5 / 3 + 4.45 / 3), 'c4 thin dot')      # the far sides both lie on this line
    F.poly([r1, (r1[0] + r2[0], r1[1] + r2[1]), r2], 'c1 thin')
    F.poly([r1, (r1[0] + r2s[0], r1[1] + r2s[1]), r2s], 'c2 thin dash')
    F.arrow((0, 0), r2s, 'c2', 'a').arrow((0, 0), r1, 'c1', 'b').arrow((0, 0), r2, 'c1', 'b')
    F.pt(0, 0, 'p4', 3.4)
    F.label(r1[0], r1[1], '(3, 1)', 'b', 'start', dx=6, dy=18)
    F.label(r2[0], r2[1], '(1, 2)', 'b', 'start', dx=2, dy=-11)
    F.label(r2s[0], r2s[1], '(0, 5/3)', 'a', 'end', dx=-9, dy=5)
    F.label(2.15, 1.5, 'area 5', 's', 'middle', halo=False)
    return F


@figure('la-determinant-area', (CH4, '4.1 Determinants'),
        'The determinant as an area factor. The matrix with columns (3, 1) and (1, 2) carries the unit square to the parallelogram on those columns, whose area is |det A| = 3·2 − 1·1 = 5.',
        'The unit square and the parallelogram spanned by the vectors (3, 1) and (1, 2), five times its area.')
def _(n):
    F = Fig(n, (-0.7, 4.7), (-0.5, 3.5), equal=True)
    F.axes(xt=[1, 2, 3, 4], yt=[1, 2, 3], xl='', yl='')
    F.region([(0, 0), (3, 1), (4, 3), (1, 2)], 'f1s')
    F.region([(0, 0), (1, 0), (1, 1), (0, 1)], 'f2s', layer='mid')
    F.arrow((0, 0), (3, 1), 'c1', 'b').arrow((0, 0), (1, 2), 'c1', 'b')
    F.label(3, 1, 'A' + B('e', '₁') + ' = (3, 1)', 'b s', 'start', dx=8, dy=14)
    F.label(1, 2, 'A' + B('e', '₂') + ' = (1, 2)', 'b s', 'end', dx=8, dy=-12)
    F.label(2.3, 1.75, 'area 5', 'b', 'middle', halo=False)
    F.label(0.5, 0.42, 'area 1', 'a s', 'middle', halo=False)
    return F


@figure('la-rotation', (CH4, '4.2 Linear Transformations'),
        'A linear transformation is known completely by what it does to a basis. Rotation through θ sends e₁ to (cos θ, sin θ) and e₂ to (−sin θ, cos θ); those two images are the columns of its matrix. The unit square turns without changing area, so the determinant is 1.',
        'The unit square and its image after a rotation through 45 degrees, with the images of the two standard basis vectors drawn as arrows.')
def _(n):
    F = Fig(n, (-1.35, 1.9), (-0.35, 1.75), equal=True)
    F.axes(xl='', yl='')
    t = pi / 4
    c, s = cos(t), sin(t)
    F.poly([(0, 0), (1, 0), (1, 1), (0, 1)], 'c4 thin dash', close=True)
    F.region([(0, 0), (c, s), (c - s, s + c), (-s, c)], 'f1s')
    F.arrow((0, 0), (1, 0), 'c4', 'k').arrow((0, 0), (0, 1), 'c4', 'k')
    F.arrow((0, 0), (c, s), 'c1 thick', 'b').arrow((0, 0), (-s, c), 'c2 thick', 'a')
    F.arc(0, 0, 0.36, 0, t, 'c4 thin')
    F.label(0.46, 0.17, 'θ', 'g s', 'start')
    F.label(1, 0, B('e', '₁'), '', 'middle', dx=-14, dy=20).label(0, 1, B('e', '₂'), '', 'start', dx=9, dy=-2)
    F.label(1, s, '(cos θ, sin θ)', 'b s', 'start', dx=9, dy=4)      # to the right of the square's dashed edge
    F.label(-s, c, '(−sin θ, cos θ)', 'a s', 'end', dx=-9, dy=2)
    return F


# ============================ Chapter 5 ======================================

@figure('la-eigenvectors', (CH5, '5.1 The Eigenvalue Problem'),
        'Eigenvectors are the directions a matrix does not turn. For the Markov matrix with columns (0.8, 0.2) and (0.3, 0.7), a typical vector x is turned by M, but v₁ is left exactly where it is (λ₁ = 1) and v₂ is halved along its own line (λ₂ = ½).',
        'Three vectors and their images under a matrix: a typical vector changes direction, one eigenvector is unchanged, and another eigenvector is halved along the same line.')
def _(n):
    F = Fig(n, (-0.75, 2.45), (-1.35, 1.75), equal=True)
    F.axes(xt=[1, 2], yt=[-1, 1], xl='', yl='')
    M = lambda v: (0.8 * v[0] + 0.3 * v[1], 0.2 * v[0] + 0.7 * v[1])
    F.line((-0.6, -0.4), (2.4, 1.6), 'c4 thin dot').line((-0.7, 0.7), (1.3, -1.3), 'c4 thin dot')
    v1, v2, x = (1.5, 1.0), (1.0, -1.0), (0.2, 1.45)
    F.arrow((0, 0), x, 'c4', 'k').arrow((0, 0), M(x), 'c4 thin dash', 'k')
    F.arrow((0, 0), v1, 'c1 thick', 'b')
    F.arrow((0, 0), v2, 'c2', 'a').arrow((0, 0), M(v2), 'c2 thick', 'a')
    F.label(x[0], x[1], B('x'), '', 'end', dx=-8, dy=2).label(M(x)[0], M(x)[1], 'M' + B('x'), '', 'start', dx=8, dy=-2)
    F.label(v1[0], v1[1], 'M' + B('v', '₁') + ' = ' + B('v', '₁'), 'b', 'start', dx=8, dy=14)
    F.label(v2[0], v2[1], B('v', '₂'), 'a', 'start', dx=8, dy=6)
    F.label(0.5, -0.5, 'M' + B('v', '₂') + ' = ½' + B('v', '₂'), 'a s', 'start', dx=16, dy=-2)
    return F


@figure('la-markov', (CH5, '5.3 Discrete Dynamical Systems'),
        'A Markov chain settling down, for the Markov matrix pictured in Section 5.1, with columns (0.8, 0.2) and (0.3, 0.7). Starting from u₀ = (0, 1), each step moves the state along the line of probability vectors and halves its distance from the steady state q = (0.6, 0.4), because the other eigenvalue is ½.',
        'Points on the line x plus y equals 1, starting at (0, 1) and stepping toward the steady state (0.6, 0.4), each step half as long as the one before.')
def _(n):
    F = Fig(n, (-0.14, 1.3), (-0.13, 1.16), equal=True)
    F.axes(xt=[0.2, 0.4, 0.6, 0.8, 1], yt=[0.2, 0.4, 0.6, 0.8, 1], xl='state 1', yl='state 2', ylab={1: ''})
    F.line((0, 1), (1, 0), 'c4 thin')
    u = [(0.6 - 0.6 * 0.5 ** k, 0.4 + 0.6 * 0.5 ** k) for k in range(7)]
    off = 0.045
    for k in range(4):
        a, b = u[k], u[k + 1]
        F.arrow((a[0] + off + 0.012, a[1] + off - 0.012), (b[0] + off - 0.012, b[1] + off + 0.012), 'c3 thin', 's')
    for k, p in enumerate(u):
        F.pt(p[0], p[1], 'p1', 4.2 if k < 4 else 3)
    F.pt(0.6, 0.4, 'o2', 6.5)
    names = ['₀', '₁', '₂', '₃']
    for k in range(4):
        F.label(u[k][0], u[k][1], B('u', names[k]), 'b', 'end', dx=-9, dy=14)
    F.label(0.6, 0.4, B('q') + ' = (0.6, 0.4)', 'a', 'start', dx=12, dy=-6)
    F.label(0.86, 0.14, 'x + y = 1', 'g s', 'start', dx=8, dy=-4)
    return F


# ============================ Chapter 6 ======================================

@figure('la-quadratic-form', (CH6, '6.2 Positive Definite'),
        'A positive definite matrix makes xᵀSx a bowl, and its level curves are ellipses. For the matrix with rows (2, −1) and (−1, 2) the curve xᵀSx = 1 has its axes along the eigenvectors, with half-lengths 1/√λ: 1/√3 for λ₁ = 3 and 1 for λ₂ = 1.',
        'Two nested ellipses tilted at 45 degrees, level curves of a positive definite quadratic form, with the two principal axes drawn along the eigenvectors.')
def _(n):
    F = Fig(n, (-1.75, 1.75), (-1.2, 1.2), equal=True)
    F.axes(xt=[-1, 1], yt=[-1, 1], xl='x', yl='y')
    r = 1 / sqrt(2)

    def ell(k):
        return (lambda t: k * (cos(t) * r + sin(t) / sqrt(3) * r)), (lambda t: k * (cos(t) * r - sin(t) / sqrt(3) * r))

    fx, fy = ell(0.55)         # a second level curve, inside the first
    F.param(fx, fy, 0, 2 * pi, 'c3 thin', draw=True, close=True)
    fx, fy = ell(1.0)
    F.param(fx, fy, 0, 2 * pi, 'c1', draw=True, close=True)
    F.arrow((0, 0), (r, r), 'c2 thick', 'a').arrow((0, 0), (r / sqrt(3), -r / sqrt(3)), 'c2 thick', 'a')
    F.label(r, r, '1/√λ₂ = 1', 'a s', 'start', dx=10, dy=-4)
    F.label(r / sqrt(3), -r / sqrt(3), '1/√λ₁ = 1/√3', 'a s', 'start', dx=14, dy=18)
    F.label(-0.78, -0.66, B('x') + 'ᵀS' + B('x') + ' = 1', 'b', 'end', dx=-8, dy=14)
    return F


@figure('la-svd', (CH6, '6.3 Singular Value Decomposition'),
        'The SVD in one picture, for the matrix with rows (2, 2) and (−1, 1). It carries the unit circle to an ellipse; the perpendicular inputs v₁, v₂ are exactly the ones that land on the axes of the ellipse, as σ₁u₁ and σ₂u₂, with σ₁ = 2√2 and σ₂ = √2.',
        'The unit circle with two perpendicular unit vectors v 1 and v 2, and the ellipse it is mapped to, whose semi-axes are sigma 1 u 1 and sigma 2 u 2.')
def _(n):
    F = Fig(n, (-3.6, 3.6), (-2.25, 2.25), equal=True)
    F.axes(xl='', yl='')
    r = 1 / sqrt(2)
    F.circle(0, 0, 1, 'c3 dash')
    F.param(lambda t: 2 * sqrt(2) * cos(t), lambda t: sqrt(2) * sin(t), 0, 2 * pi, 'c1', draw=True, close=True)
    F.arrow((0, 0), (r, r), 'c3 thick', 's').arrow((0, 0), (-r, r), 'c3 thick', 's')
    F.arrow((0, 0), (2 * sqrt(2), 0), 'c2 thick', 'a').arrow((0, 0), (0, sqrt(2)), 'c2 thick', 'a')
    F.label(r, r, B('v', '₁'), 'b', 'start', dx=7, dy=-4).label(-r, r, B('v', '₂'), 'b', 'end', dx=-7, dy=-4)
    F.label(1.75, 0, 'A' + B('v', '₁') + ' = σ₁' + B('u', '₁'), 'a s', 'middle', dy=22)
    F.label(0, sqrt(2), 'A' + B('v', '₂') + ' = σ₂' + B('u', '₂'), 'a s', 'start', dx=10, dy=-8)
    F.label(-2.35, -1.05, 'image of the unit circle', 'b s', 'middle', dy=24)
    return F


@figure('la-low-rank', (CH6, '6.3 Singular Value Decomposition'),
        'Why truncating the SVD works. If the singular values are 10, 3 and 1, keeping only the first term already captures most of the matrix; the error of that rank-one approximation is what was thrown away, √(3² + 1²) = √10.',
        'A bar chart of three singular values, 10, 3 and 1; the first is marked as kept and the other two as discarded.')
def _(n):
    F = Fig(n, (0.2, 4.6), (-0.9, 11.4))
    F.axes(xt=[], yt=[2, 4, 6, 8, 10], xl='', yl='')
    vals = [10, 3, 1]
    for i, v in enumerate(vals):
        F.rect(i + 0.72, 0, 0.56, v, 'f1s' if i == 0 else 'f2s')
        F.label(i + 1, v, 'σ' + '₁₂₃'[i] + ' = ' + str(v), 'b' if i == 0 else 'a', 'middle', dy=-9)
        F.label(i + 1, 0, str(i + 1), 'g s up', 'middle', dy=19, halo=False)
    F.label(1, 5.2, 'kept in A₁', 'b s', 'middle')
    F.label(3.42, 5.9, 'discarded:', 'a s', 'middle')
    F.label(3.42, 4.6, '‖A − A₁‖<tspan dy="4" font-size="10.5">F</tspan><tspan dy="-4"> = √10</tspan>', 'a s', 'middle')
    return F


def place(name, file, anchor, caption, title):
    """Insert the figure at the end of the section that `anchor` starts."""
    path = os.path.join(ROOT, file)
    text = open(path, encoding='utf-8').read()
    if f'figures/{name}.svg' in text:
        return False
    rel = os.path.relpath(os.path.join(OUT, name + '.svg'), os.path.dirname(path)).replace(os.sep, '/')
    block = f'![{title}]({rel})\n\n*Figure. {caption}*'
    lines = text.rstrip('\n').split('\n')
    if anchor == 'END':
        at = len(lines)
    else:
        start = next((i for i, l in enumerate(lines) if l.startswith('## ') and anchor in l), None)
        if start is None:
            raise SystemExit(f'{file}: no heading contains {anchor!r}')
        at = next((i for i in range(start + 1, len(lines)) if lines[i].startswith('## ') or lines[i].strip() == '---'), len(lines))
    while at > 0 and not lines[at - 1].strip():
        at -= 1
    lines[at:at] = ['', block, '']
    open(path, 'w', encoding='utf-8').write(re.sub(r'\n{3,}', '\n\n', '\n'.join(lines)).rstrip('\n') + '\n')
    return True


def main(argv):
    for name, places, caption, title, fn in FIGS:
        fn(name).save(OUT, title)
    print(f'{len(FIGS)} figures drawn in figures/')
    if '--place' in argv:
        n = sum(place(name, f, a, caption, title) for name, places, caption, title, fn in FIGS for f, a in places)
        print(f'{n} figure references inserted')


if __name__ == '__main__':
    main(sys.argv[1:])
