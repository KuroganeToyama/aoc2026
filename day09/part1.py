import sys

# Directions: 0=up, 1=right, 2=down, 3=left
DR = [(-1, 0), (0, 1), (1, 0), (0, -1)]
SHAPES = {
    '|': (1, 0, 1, 0),
    '-': (0, 1, 0, 1),
    'F': (0, 1, 1, 0),
    '7': (0, 0, 1, 1),
    'L': (1, 1, 0, 0),
    'J': (1, 0, 0, 1),
}
COST = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}


def solve(grid):
    H, W = len(grid), len(grid[0])
    # edge state: None unknown, 0 absent, 1 present
    # h[r][c]: edge between (r,c) and (r,c+1); v[r][c]: between (r,c) and (r+1,c)
    h = [[None] * (W - 1) for _ in range(H)]
    v = [[None] * W for _ in range(H - 1)]

    def get(r, c, d):
        if d == 0:
            return 0 if r == 0 else v[r - 1][c]
        if d == 2:
            return 0 if r == H - 1 else v[r][c]
        if d == 3:
            return 0 if c == 0 else h[r][c - 1]
        return 0 if c == W - 1 else h[r][c]

    def put(r, c, d, val):
        if d == 0:
            if r == 0: return False
            cur, (a, b, arr) = v[r - 1][c], (r - 1, c, v)
        elif d == 2:
            if r == H - 1: return False
            cur, (a, b, arr) = v[r][c], (r, c, v)
        elif d == 3:
            if c == 0: return False
            cur, (a, b, arr) = h[r][c - 1], (r, c - 1, h)
        else:
            if c == W - 1: return False
            cur, (a, b, arr) = h[r][c], (r, c, h)
        if cur is None:
            arr[a][b] = val
            return True
        assert cur == val, "contradiction"
        return False

    # Obstructions have no edges; known traces fix their edges
    for r in range(H):
        for c in range(W):
            ch = grid[r][c]
            if ch == '#':
                for d in range(4):
                    put(r, c, d, 0)
            elif ch in SHAPES:
                for d in range(4):
                    put(r, c, d, SHAPES[ch][d])

    changed = True
    while changed:
        changed = False
        for r in range(H):
            for c in range(W):
                if grid[r][c] == '#':
                    continue
                known = [get(r, c, d) for d in range(4)]
                if None not in known:
                    continue
                cands = [s for s in SHAPES.values()
                         if all(k is None or k == s[d] for d, k in enumerate(known))]
                for d in range(4):
                    if known[d] is None:
                        vals = {s[d] for s in cands}
                        if len(vals) == 1 and put(r, c, d, vals.pop()):
                            changed = True

    total = 0
    for r in range(H):
        for c in range(W):
            if grid[r][c] == '#':
                continue
            known = tuple(get(r, c, d) for d in range(4))
            for ch, s in SHAPES.items():
                if s == known:
                    total += COST[ch] * (1 + r + 1000 * c)
    return total


if __name__ == '__main__':
    path = sys.argv[1] if len(sys.argv) > 1 else 'input.txt'
    with open(path) as f:
        grid = [line.rstrip('\n') for line in f if line.strip()]
    print(solve(grid))
