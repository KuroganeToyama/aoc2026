import re
import sys


def parse(text):
    return re.findall(r"\[([^\]]+)\]", text)


def press(button, v):
    if button == "oct":
        return int(oct(v)[2:])
    if button == "bksp":
        return v // 10
    if button.startswith("*"):
        return v * int(button[1:])
    if button.startswith("/"):
        return v // int(button[1:])
    if "->" in button:
        a, b = button.split("->")
        return int(str(v).replace(a, b))
    # plain append
    return int(button) if v == 0 else int(str(v) + button)


def solve(buttons, presses=3):
    reachable = {0}
    frontier = {0}
    for _ in range(presses):
        frontier = {press(b, v) for v in frontier for b in buttons}
        reachable |= frontier
    return sum(reachable)


if __name__ == "__main__":
    example = parse("[9] [*9] [/2] [1->9] [oct] [bksp]")
    assert solve(example) == 4268, solve(example)
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        print(solve(parse(f.read())))
