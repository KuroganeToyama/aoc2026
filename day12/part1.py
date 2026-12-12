import re
import sys
import heapq
from collections import deque, defaultdict

N, E, S, W = 0, 1, 2, 3
DIRS = {N: (-1, 0), E: (0, 1), S: (1, 0), W: (0, -1)}
OPP = {N: S, S: N, E: W, W: E}


def parse(path):
    txt = open(path).read()
    parts = re.split(r'Room "(.)":', txt)[1:]
    rooms = {}
    for i in range(0, len(parts), 2):
        lines = [l.strip() for l in parts[i + 1].split('\n') if l.strip()]
        n = len(lines) // 2
        rooms[parts[i]] = (lines[:n], lines[n:])
    return rooms


def mundane_ports(grid):
    """Port-to-port distances inside a single mundane room."""
    n = len(grid)
    m = n // 2
    pos = {N: (0, m), E: (m, n - 1), S: (n - 1, m), W: (m, 0)}

    def bfs(s):
        d = {s: 0}
        q = deque([s])
        while q:
            r, c = q.popleft()
            for dr, dc in DIRS.values():
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == '.' and (nr, nc) not in d:
                    d[(nr, nc)] = d[(r, c)] + 1
                    q.append((nr, nc))
        return d

    dist = {}
    for a, pa in pos.items():
        d = bfs(pa)
        for b, pb in pos.items():
            if a != b and pb in d:
                dist[((a, 0), (b, 0))] = d[pb]
    return dist


def solve(path, expansions, root='T'):
    rooms = parse(path)
    n = len(next(iter(rooms.values()))[0])
    # level-k block of type X: n^k x n^k mundane rooms.
    # Represented as dict {(port, port): dist} over "useful" boundary ports,
    # port = (side, index along side); only ports linked to another port are kept.
    cur = {k: mundane_ports(g) for k, (t, g) in rooms.items()}
    levels = expansions + 1
    span = 1  # ports per side of a child block
    for lvl in range(1, levels + 1):
        nxt = {}
        for name, (tmpl, _) in rooms.items():
            # build graph over child ports
            adj = defaultdict(list)
            child_ports = {}
            for r in range(n):
                for c in range(n):
                    d = cur[tmpl[r][c]]
                    ps = set()
                    for (a, b), w in d.items():
                        adj[(r, c, a)].append(((r, c, b), w))
                        ps.add(a)
                    child_ports[(r, c)] = ps
            for (r, c), ps in child_ports.items():
                for (side, idx) in ps:
                    dr, dc = DIRS[side]
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < n and (OPP[side], idx) in child_ports[(nr, nc)]:
                        adj[(r, c, (side, idx))].append(((nr, nc, (OPP[side], idx)), 1))
            # parent boundary ports
            bnd = {}
            for (r, c), ps in child_ports.items():
                for (side, idx) in ps:
                    if side == N and r == 0:
                        bnd[(r, c, (side, idx))] = (N, c * span + idx)
                    elif side == S and r == n - 1:
                        bnd[(r, c, (side, idx))] = (S, c * span + idx)
                    elif side == W and c == 0:
                        bnd[(r, c, (side, idx))] = (W, r * span + idx)
                    elif side == E and c == n - 1:
                        bnd[(r, c, (side, idx))] = (E, r * span + idx)
            res = {}
            for src, sp in bnd.items():
                dist = {src: 0}
                pq = [(0, src)]
                while pq:
                    dd, u = heapq.heappop(pq)
                    if dd > dist[u]:
                        continue
                    for v, w in adj[u]:
                        nd = dd + w
                        if nd < dist.get(v, 1 << 62):
                            dist[v] = nd
                            heapq.heappush(pq, (nd, v))
                for dst, dp in bnd.items():
                    if dst != src and dst in dist:
                        res[(sp, dp)] = dist[dst]
            nxt[name] = res
        cur = nxt
        span *= n
    top = cur[root]
    return min(w for ((a, _), (b, _)), w in top.items() if a == W and b == E)


if __name__ == '__main__':
    path = sys.argv[1] if len(sys.argv) > 1 else 'input.txt'
    exp = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    print(solve(path, exp))
