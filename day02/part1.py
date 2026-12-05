from pathlib import Path

COLORS = "roygbv"


def distance(program: str) -> int:
    pos = 0  # index into COLORS; robot starts on red
    total = 0
    for ch in program:
        step = (COLORS.index(ch) - pos) % 6 or 6
        total += step
        pos = (pos + step) % 6
    return total


if __name__ == "__main__":
    program = "".join((Path(__file__).parent / "input.txt").read_text().split())
    print(distance(program))
