import sys


def count_squares(lines):
    grid = [line for line in lines if line]
    trees = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"]
    tree_set = set(trees)

    # Treat each ordered pair (p, q) as a square edge, then rotate it 90 degrees
    # one way to find the other two corners. Every square is counted once per
    # edge going around it in that direction, so 4 times in all.
    total = 0
    for pr, pc in trees:
        for qr, qc in trees:
            if (pr, pc) == (qr, qc):
                continue
            dr, dc = qr - pr, qc - pc
            if (pr - dc, pc + dr) in tree_set and (qr - dc, qc + dr) in tree_set:
                total += 1
    return total // 4


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        print(count_squares(f.read().splitlines()))


if __name__ == "__main__":
    main()
