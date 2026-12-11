import re
import sys

LINE_RE = re.compile(
    r"^acc = (?:acc \+ (?P<add>-?\d+)|(?P<sub>-?\d+) - acc)"
    r"(?: if acc (?P<op>[<>]) (?P<y>-?\d+))?$"
)


def run(lines, acc):
    for line in lines:
        line = line.strip()
        if not line:
            continue
        m = LINE_RE.match(line)
        if not m:
            raise ValueError(f"Unparseable line: {line!r}")
        if m["op"]:
            y = int(m["y"])
            if m["op"] == "<" and not acc < y:
                continue
            if m["op"] == ">" and not acc > y:
                continue
        if m["add"] is not None:
            acc = acc + int(m["add"])
        else:
            acc = int(m["sub"]) - acc
    return acc


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        lines = f.readlines()
    print(run(lines, 2026))


if __name__ == "__main__":
    main()
