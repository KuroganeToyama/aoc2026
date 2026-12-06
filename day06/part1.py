from collections import defaultdict, deque
from pathlib import Path


def parse(text):
    adj = defaultdict(set)
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        src, rest = line.split("-", 1)
        for dst in rest.split(","):
            dst = dst.strip()
            if dst:
                adj[src].add(dst)
                adj[dst].add(src)
    return adj


def bfs(adj, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        node = q.popleft()
        for nxt in adj[node]:
            if nxt not in dist:
                dist[nxt] = dist[node] + 1
                q.append(nxt)
    return dist


def solve(text):
    adj = parse(text)
    # In a square grid, the four corners are the only lights with 2 connections.
    corners = [n for n, nb in adj.items() if len(nb) == 2]
    assert len(corners) == 4, f"expected 4 corners, found {len(corners)}"
    dists = [bfs(adj, c) for c in corners]
    # The center is the unique light equidistant from all four corners.
    centers = [n for n in adj if len({d[n] for d in dists}) == 1]
    assert len(centers) == 1, f"expected 1 center, found {centers}"
    return centers[0]

if __name__ == "__main__":
    print(solve(Path(__file__).with_name("input.txt").read_text()))
