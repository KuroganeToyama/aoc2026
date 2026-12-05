import sys


def count_squares(lines):
    grid = [line for line in lines if line]
    trees = {(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"}
    rows = {}
    for r, c in trees:
        rows.setdefault(r, []).append(c)

    total = 0
    for r, cols in rows.items():
        cols.sort()
        for i, c1 in enumerate(cols):
            for c2 in cols[i + 1:]:
                d = c2 - c1
                if (r + d, c1) in trees and (r + d, c2) in trees:
                    total += 1
    return total


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        print(count_squares(f.read().splitlines()))


if __name__ == "__main__":
    main()
