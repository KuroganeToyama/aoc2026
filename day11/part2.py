import sys

from part1 import LINE_RE

TARGET = 2026
INF = 10**100  # stands in for an unbounded accumulator value


def parse(lines):
    prog = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        m = LINE_RE.match(line)
        if not m:
            raise ValueError(f"Unparseable line: {line!r}")
        if m["add"] is not None:
            instr = (1, int(m["add"]))  # acc -> acc + X
        else:
            instr = (-1, int(m["sub"]))  # acc -> X - acc
        cond = (m["op"], int(m["y"])) if m["op"] else None
        prog.append((instr, cond))
    return prog


def normalize(ivs):
    """Sort and merge overlapping/adjacent closed integer intervals."""
    ivs = sorted(iv for iv in ivs if iv[0] <= iv[1])
    out = []
    for lo, hi in ivs:
        if out and lo <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], hi))
        else:
            out.append((lo, hi))
    return out


def inverse(ivs, instr):
    """Preimage of a set of acc values under the (bijective) instruction."""
    k, x = instr
    if k == 1:  # acc + x in [lo, hi]  <=>  acc in [lo - x, hi - x]
        return [(lo - x, hi - x) for lo, hi in ivs]
    # x - acc in [lo, hi]  <=>  acc in [x - hi, x - lo]
    return [(x - hi, x - lo) for lo, hi in ivs]


def clip(ivs, lo, hi):
    return [(max(a, lo), min(b, hi)) for a, b in ivs]


def solve(lines, target=TARGET):
    # Walk the program backwards, tracking the set of acc values at each
    # point that end up producing the target.
    good = [(target, target)]
    for instr, cond in reversed(parse(lines)):
        pre = inverse(good, instr)
        if cond is None:
            good = normalize(pre)
            continue
        op, y = cond
        if op == "<":
            run_range, skip_range = (-INF, y - 1), (y, INF)
        else:
            run_range, skip_range = (y + 1, INF), (-INF, y)
        good = normalize(clip(pre, *run_range) + clip(good, *skip_range))
    for lo, hi in good:
        if lo <= -INF // 2 or hi >= INF // 2:
            raise ValueError("infinitely many solutions")
    return good


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        lines = f.readlines()
    print(sum(hi - lo + 1 for lo, hi in solve(lines)))


if __name__ == "__main__":
    main()
