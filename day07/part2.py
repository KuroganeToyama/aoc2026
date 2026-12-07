"""Locate X.

The location named X is defined relative to locations that are never given a
definition of their own, so it can't be found by just following references
like in part 1. But the instructions also constrain locations "backwards":
a name can be described several times, and "Z is between A and B" pins down B
once Z and A are known. Treating every instruction as a linear equation and
solving the whole system exactly determines X.
"""
import re
from fractions import Fraction

TARGET = "X"

# Each instruction becomes: sum(coef * pos[name]) == (rhs_x, rhs_y)
equations = []
with open("input.txt") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        if m := re.fullmatch(r"(\w+) is at ([+-]?\d+),([+-]?\d+)", line):
            coefs = {m[1]: Fraction(1)}
            rhs = (Fraction(int(m[2])), Fraction(int(m[3])))
        elif m := re.fullmatch(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)", line):
            coefs = {m[1]: Fraction(1)}
            coefs[m[4]] = coefs.get(m[4], Fraction(0)) - 1
            rhs = (Fraction(int(m[2])), Fraction(int(m[3])))
        elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
            coefs = {m[1]: Fraction(2)}
            coefs[m[2]] = coefs.get(m[2], Fraction(0)) - 1
            coefs[m[3]] = coefs.get(m[3], Fraction(0)) - 1
            rhs = (Fraction(0), Fraction(0))
        else:
            raise ValueError(f"Unrecognized line: {line}")
        equations.append(({k: v for k, v in coefs.items() if v}, rhs))


def axpy(dst, dst_rhs, c, src, src_rhs):
    """Return dst - c * src (both the coefficients and the right-hand side)."""
    out = dict(dst)
    for k, v in src.items():
        out[k] = out.get(k, Fraction(0)) - c * v
    out = {k: v for k, v in out.items() if v}
    return out, (dst_rhs[0] - c * src_rhs[0], dst_rhs[1] - c * src_rhs[1])


# Sparse Gauss-Jordan elimination, keeping the pivot rows fully reduced.
pivots = {}  # pivot variable -> (coefs with coefs[var] == 1, rhs)
for coefs, rhs in equations:
    while hit := next((v for v in coefs if v in pivots), None):
        coefs, rhs = axpy(coefs, rhs, coefs[hit], *pivots[hit])
    if not coefs:
        if rhs != (0, 0):
            raise ValueError("Instructions contradict each other")
        continue
    var = next(iter(coefs))
    c = coefs[var]
    coefs = {k: v / c for k, v in coefs.items()}
    rhs = (rhs[0] / c, rhs[1] / c)
    for u, (ucoefs, urhs) in pivots.items():
        if var in ucoefs:
            pivots[u] = axpy(ucoefs, urhs, ucoefs[var], coefs, rhs)
    pivots[var] = (coefs, rhs)

row = pivots.get(TARGET)
if row is None or len(row[0]) != 1:
    raise ValueError(f"{TARGET} is not uniquely determined")
x, y = row[1]


def fmt(v):
    return str(v.numerator) if v.denominator == 1 else str(float(v))


print(f"{fmt(x)},{fmt(y)}")
