import re
import sys
from fractions import Fraction

sys.setrecursionlimit(10000)

rules = {}
with open("input.txt") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        if m := re.fullmatch(r"(\w+) is at ([+-]?\d+),([+-]?\d+)", line):
            rules[m[1]] = ("at", int(m[2]), int(m[3]))
        elif m := re.fullmatch(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)", line):
            rules[m[1]] = ("from", int(m[2]), int(m[3]), m[4])
        elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
            rules[m[1]] = ("between", m[2], m[3])
        else:
            raise ValueError(f"Unrecognized line: {line}")

cache = {}


def locate(name):
    if name in cache:
        return cache[name]
    rule = rules[name]
    if rule[0] == "at":
        pos = (Fraction(rule[1]), Fraction(rule[2]))
    elif rule[0] == "from":
        bx, by = locate(rule[3])
        pos = (bx + rule[1], by + rule[2])
    else:
        ax, ay = locate(rule[1])
        bx, by = locate(rule[2])
        pos = ((ax + bx) / 2, (ay + by) / 2)
    cache[name] = pos
    return pos


def fmt(v):
    return str(v.numerator) if v.denominator == 1 else str(float(v))


x, y = locate("SHOVEL")
print(f"{fmt(x)},{fmt(y)}")
