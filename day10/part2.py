import heapq
import sys
from collections import deque
from math import prod

DIRS = ((-1, 0), (1, 0), (0, -1), (0, 1))  # U D L R


def compartment(grid, start):
    """Cells reachable from start (flood fill)."""
    seen = {start}
    q = deque([start])
    while q:
        r, c = q.popleft()
        for dr, dc in DIRS:
            n = (r + dr, c + dc)
            if grid[n[0]][n[1]] != "#" and n not in seen:
                seen.add(n)
                q.append(n)
    return seen


def solve_region(grid):
    grid = [list(row) for row in grid]
    robots = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "@"]

    # Build a per-robot move table over its own compartment. Robots in this puzzle
    # never share a compartment, so they cannot block one another.
    tables = {}
    for rr, rc in robots:
        cells = compartment(grid, (rr, rc))
        if any(other in cells for other in robots if other != (rr, rc)):
            raise ValueError("robots share a compartment; collisions not handled")
        # Signature relative to the start: identical compartments behave identically.
        sig = frozenset((r - rr, c - rc, grid[r][c] == "S") for r, c in cells)
        if sig in tables:
            continue
        order = sorted(cells)
        idx = {cell: i for i, cell in enumerate(order)}
        moves = []
        for r, c in order:
            moves.append(tuple(idx.get((r + dr, c + dc), idx[(r, c)]) for dr, dc in DIRS))
        goal = {idx[cell] for cell in order if grid[cell[0]][cell[1]] == "S"}
        tables[sig] = (moves, goal, idx[(rr, rc)])

    tables = list(tables.values())
    k = len(tables)
    if k == 1:
        tables.append(tables[0])  # duplicate so the pair heuristic still applies
        k = 2

    # Exact distance-to-goal for every pair of robots, by backward BFS over the
    # pair's joint state. The max over pairs is an admissible, consistent A* heuristic.
    pairs = []
    for i in range(k):
        for j in range(i + 1, k):
            pairs.append((i, j, pair_distances(tables[i], tables[j])))

    def h(state):
        best = 0
        for i, j, dist in pairs:
            v = dist[state[i]][state[j]]
            if v > best:
                best = v
        return best

    start = tuple(t[2] for t in tables)
    g = {start: 0}
    heap = [(h(start), 0, start)]
    while heap:
        f, gs, state = heapq.heappop(heap)
        if gs > g[state]:
            continue
        if f == gs:  # h == 0 means every robot is in its shelter
            return gs
        for d in range(4):
            ns = tuple(t[0][p][d] for p, t in zip(state, tables))
            if gs + 1 < g.get(ns, INF):
                hn = h(ns)
                if hn < INF:
                    g[ns] = gs + 1
                    heapq.heappush(heap, (gs + 1 + hn, gs + 1, ns))
    raise ValueError("no solution")


INF = float("inf")


def pair_distances(a, b):
    """dist[x][y] = fewest broadcasts taking robots at x (in a) and y (in b) to both shelters."""
    (ma, ga, _), (mb, gb, _) = a, b
    na, nb = len(ma), len(mb)
    preds_a = [[[] for _ in range(na)] for _ in range(4)]
    preds_b = [[[] for _ in range(nb)] for _ in range(4)]
    for x in range(na):
        for d in range(4):
            preds_a[d][ma[x][d]].append(x)
    for y in range(nb):
        for d in range(4):
            preds_b[d][mb[y][d]].append(y)
    dist = [[INF] * nb for _ in range(na)]
    q = deque()
    for x in ga:
        for y in gb:
            dist[x][y] = 0
            q.append((x, y))
    while q:
        x, y = q.popleft()
        nd = dist[x][y] + 1
        for d in range(4):
            for px in preds_a[d][x]:
                row = dist[px]
                for py in preds_b[d][y]:
                    if row[py] == INF:
                        row[py] = nd
                        q.append((px, py))
    return dist


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    text = open(path).read().strip()
    regions = [block.splitlines() for block in text.split("\n\n")]
    results = [solve_region(g) for g in regions]
    print(results)
    print(prod(results))


if __name__ == "__main__":
    main()
