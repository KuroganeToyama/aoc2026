from fractions import Fraction
from itertools import product
from pathlib import Path

from part1 import bfs, parse

ANCHORS = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
TARGET = "2026"


def grid_coords(adj):
    """Assign (x, y) grid coordinates (0..N-1) to every light, in some orientation."""
    n = round(len(adj) ** 0.5)
    assert n * n == len(adj), "grid is not square"
    corners = [k for k, nb in adj.items() if len(nb) == 2]
    a = corners[0]
    da = bfs(adj, a)
    # A corner sharing a side with `a` is n-1 steps away (the opposite one is 2n-2).
    b = next(c for c in corners if da[c] == n - 1)
    db = bfs(adj, b)
    coords = {}
    for k in adj:
        # da = x + y, db = (n-1-x) + y
        x2 = da[k] - db[k] + n - 1
        assert x2 % 2 == 0
        x = x2 // 2
        coords[k] = (x, da[k] - x)
    return coords


def orientations():
    """The 8 rotations/reflections of the plane as 2x2 integer matrices."""
    for swap, sx, sy in product((False, True), (1, -1), (1, -1)):
        if swap:
            yield ((0, sx), (sy, 0))
        else:
            yield ((sx, 0), (0, sy))


def apply(m, v):
    return (m[0][0] * v[0] + m[0][1] * v[1], m[1][0] * v[0] + m[1][1] * v[1])


def solve(text, anchors, target):
    coords = grid_coords(parse(text))
    ids = list(anchors)
    g = [coords[i] for i in ids]
    p = [anchors[i] for i in ids]
    d = (p[1][0] - p[0][0], p[1][1] - p[0][1])
    results = set()
    for m in orientations():
        v = apply(m, (g[1][0] - g[0][0], g[1][1] - g[0][1]))
        vv = v[0] ** 2 + v[1] ** 2
        if vv == 0:
            continue
        s = Fraction(d[0] * v[0] + d[1] * v[1], vv)
        if s <= 0 or (s * v[0], s * v[1]) != d:
            continue

        def place(gc):
            r = apply(m, (gc[0] - g[0][0], gc[1] - g[0][1]))
            return (p[0][0] + s * r[0], p[0][1] + s * r[1])

        if all(place(gc) == pc for gc, pc in zip(g, p)):
            x, y = place(coords[target])
            results.add((x, y))
    assert len(results) == 1, f"ambiguous or no placement: {results}"
    x, y = results.pop()
    fmt = lambda f: str(f.numerator) if f.denominator == 1 else str(float(f))
    return f"{fmt(x)},{fmt(y)}"


if __name__ == "__main__":
    print(solve(Path(__file__).with_name("input.txt").read_text(), ANCHORS, TARGET))
