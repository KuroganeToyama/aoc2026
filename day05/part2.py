import sys

from part1 import parse, press

LIMIT = 9999


def solve(buttons):
    seen = {0}
    stack = [0]
    while stack:
        v = stack.pop()
        for b in buttons:
            n = press(b, v)
            if n > LIMIT:
                continue  # button does nothing
            if n not in seen:
                seen.add(n)
                stack.append(n)
    return sum(seen)


if __name__ == "__main__":
    example = parse("[9] [*9] [/2] [1->9] [oct] [bksp]")
    assert solve(example) == 35332647, solve(example)
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        print(solve(parse(f.read())))
