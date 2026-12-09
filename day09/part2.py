import sys

# Directions: 0=up, 1=right, 2=down, 3=left
SHAPES = {
    '|': (1, 0, 1, 0),
    '-': (0, 1, 0, 1),
    'F': (0, 1, 1, 0),
    '7': (0, 0, 1, 1),
    'L': (1, 1, 0, 0),
    'J': (1, 0, 0, 1),
}
COST = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
SHAPE_LIST = list(SHAPES.values())
UNK = -1


class Contradiction(Exception):
    pass


def solve(grid):
    H, W = len(grid), len(grid[0])
    N = H * W
    cells = [i for i in range(N) if grid[i // W][i % W] != '#']
    total_cells = len(cells)

    # Links: horizontal link right of cell i has id i, vertical link below cell i has id N + i.
    # cell_links[i][d] = (link id, neighbour) or None if the link can never exist.
    def blocked(r, c):
        return not (0 <= r < H and 0 <= c < W) or grid[r][c] == '#'

    cell_links = [None] * N
    link_ends = {}
    for i in cells:
        r, c = divmod(i, W)
        links = [None] * 4
        if not blocked(r - 1, c):
            links[0] = (N + i - W, i - W)
        if not blocked(r, c + 1):
            links[1] = (i, i + 1)
        if not blocked(r + 1, c):
            links[2] = (N + i, i + W)
        if not blocked(r, c - 1):
            links[3] = (i - 1, i - 1)
        cell_links[i] = links
        for d, l in enumerate(links):
            if l:
                link_ends[l[0]] = (i, l[1])

    def known(state, i):
        return [0 if l is None else state[l[0]] for l in cell_links[i]]

    def set_link(state, lid, val, queue):
        cur = state[lid]
        if cur == val:
            return False
        if cur != UNK:
            raise Contradiction
        state[lid] = val
        queue.extend(link_ends[lid])
        return True

    def local(state, queue):
        """Part 1 rule: fix any side every still-possible shape agrees on."""
        while queue:
            i = queue.pop()
            k = known(state, i)
            if UNK not in k:
                if tuple(k) not in SHAPES.values():
                    raise Contradiction
                continue
            cands = [s for s in SHAPE_LIST
                     if all(x == UNK or x == s[d] for d, x in enumerate(k))]
            if not cands:
                raise Contradiction
            for d in range(4):
                if k[d] == UNK:
                    vals = {s[d] for s in cands}
                    if len(vals) == 1:
                        set_link(state, cell_links[i][d][0], vals.pop(), queue)

    def components(state):
        parent = list(range(N))
        size = [1] * N

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        closed = False
        for lid, (a, b) in link_ends.items():
            if state[lid] == 1:
                ra, rb = find(a), find(b)
                if ra == rb:
                    closed = True
                    if size[ra] < total_cells:
                        raise Contradiction  # a loop that misses some cells
                else:
                    if size[ra] < size[rb]:
                        ra, rb = rb, ra
                    parent[rb] = ra
                    size[ra] += size[rb]
        return find, closed

    def propagate(state, queue):
        while True:
            local(state, queue)
            find, closed = components(state)
            # Loop rule: never join the two ends of one chain unless that closes the full loop.
            for lid, (a, b) in link_ends.items():
                if state[lid] == UNK and find(a) == find(b):
                    set_link(state, lid, 0, queue)
            if not queue:
                return

    def pick(state):
        """Choose an unknown link at the cell with the fewest possible shapes."""
        best, best_n = None, 99
        for i in cells:
            k = known(state, i)
            if UNK not in k:
                continue
            n = sum(all(x == UNK or x == s[d] for d, x in enumerate(k)) for s in SHAPE_LIST)
            if n < best_n:
                d = k.index(UNK)
                best, best_n = cell_links[i][d][0], n
                if n == 2:
                    break
        return best

    def search(state, queue):
        try:
            propagate(state, queue)
        except Contradiction:
            return None
        lid = pick(state)
        if lid is None:
            return state
        for val in (1, 0):
            s = state[:]
            s[lid] = val
            res = search(s, list(link_ends[lid]))
            if res is not None:
                return res
        return None

    state = [UNK] * (2 * N)
    for i in cells:
        ch = grid[i // W][i % W]
        if ch in SHAPES:
            for d in range(4):
                want = SHAPES[ch][d]
                l = cell_links[i][d]
                if l is None:
                    assert want == 0, "known trace points off the board"
                else:
                    state[l[0]] = want
    sys.setrecursionlimit(100000)
    final = search(state, list(cells))
    assert final is not None, "no valid loop"

    total = 0
    rows = []
    for r in range(H):
        row = ''
        for c in range(W):
            i = r * W + c
            if grid[r][c] == '#':
                row += '#'
                continue
            k = tuple(known(final, i))
            ch = next(ch for ch, s in SHAPES.items() if s == k)
            row += ch
            total += COST[ch] * (1 + r + 1000 * c)
        rows.append(row)
    return total, rows


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if a != '-v']
    path = args[0] if args else 'input.txt'
    with open(path) as f:
        grid = [line.rstrip('\n') for line in f if line.strip()]
    total, rows = solve(grid)
    if '-v' in sys.argv:
        print('\n'.join(rows))
    print(total)
