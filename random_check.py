"""Cross-check mst_total against an independent Prim implementation on random small graphs.

Usage: python3 random_check.py [cases]
"""

import heapq
import random
import sys

from main import mst_total


def prim_total(n: int, edges) -> int:
    """Prim with a heap over an adjacency list: an independent route to the same answer."""
    adj = [[] for _ in range(n)]
    for w, u, v in edges:
        if u == v:
            continue
        adj[u].append((w, v))
        adj[v].append((w, u))
    seen = [False] * n
    total = 0
    joined = 0
    heap = [(0, 0)] if n else []
    while heap and joined < n:
        w, u = heapq.heappop(heap)
        if seen[u]:
            continue
        seen[u] = True
        joined += 1
        total += w
        for w2, v in adj[u]:
            if not seen[v]:
                heapq.heappush(heap, (w2, v))
    return total if joined == n else -1


def main() -> int:
    cases = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    random.seed(20261211)
    for case in range(cases):
        n = random.randint(1, 12)
        m = random.randint(0, 30)
        edges = []
        for _ in range(m):
            u = random.randrange(n)
            v = random.randrange(n)  # loops happen, as the brief warns
            w = random.choice([0, 1, 1, 2, 3, 3, 3, 5, 2 ** 62 - 1])
            edges.append((w, u, v))
        got = mst_total(n, list(edges))
        want = prim_total(n, edges)
        if got != want:
            print("MISMATCH case", case, "n", n, "edges", edges, "got", got, "want", want)
            return 1
    print("ok:", cases, "random graphs agree with Prim")
    return 0


if __name__ == "__main__":
    sys.exit(main())
