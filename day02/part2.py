from collections import Counter
from pathlib import Path

COLORS = "roygbv"


def distance(program: str) -> int:
    counts = Counter(COLORS.index(ch) for ch in program)
    pos = 0  # index into COLORS; robot starts on red
    total = 0
    for _ in range(len(program)):
        # Try distances 6, 5, ..., 1: the target color for distance d is (pos + d) % 6.
        for step in range(6, 0, -1):
            target = (pos + step) % 6
            if counts[target]:
                counts[target] -= 1
                total += step
                pos = target
                break
    return total


if __name__ == "__main__":
    program = "".join((Path(__file__).parent / "input.txt").read_text().split())
    print(distance(program))
