import sys
from collections import deque
from functools import lru_cache
from math import prod


def bfs(grid, start):
    h, w = len(grid), len(grid[0])
    dist = {start: 0}
    q = deque([start])
    while q:
        r, c = q.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < h and 0 <= nc < w and grid[nr][nc] != "#" and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                q.append((nr, nc))
    return dist


def solve_region(grid):
    robots = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "@"]
    shelters = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "S"]
    inf = float("inf")
    cost = []
    for rb in robots:
        d = bfs(grid, rb)
        cost.append([d.get(s, inf) for s in shelters])

    # Min-cost assignment of robots to distinct shelters (bitmask DP over shelters).
    # Robots are interchangeable, so blocking never forces extra moves: when one
    # robot is in another's way, they can simply swap target roles.
    @lru_cache(maxsize=None)
    def best(i, used):
        if i == len(robots):
            return 0
        res = inf
        for j in range(len(shelters)):
            if not used >> j & 1 and cost[i][j] < inf:
                res = min(res, cost[i][j] + best(i + 1, used | 1 << j))
        return res

    return best(0, 0)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    text = open(path).read().strip()
    regions = [block.splitlines() for block in text.split("\n\n")]
    results = [solve_region(g) for g in regions]
    print(results)
    print(prod(results))


if __name__ == "__main__":
    main()
