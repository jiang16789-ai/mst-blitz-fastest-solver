"""Exact minimum spanning tree over one graph file, read from /input and answered in /output.

The harness drops one file, /input/<id>.in, and reads /output/<id>.out: the
first line holds n and m, then m lines of "u v w". The answer is the MST total
as an exact integer, or -1 when the graph is not connected. Standard input and
standard output are never used by the grader, so the program only touches files.

Kruskal on the edge list, sorted by weight, with union-find over negative sizes:
the cheapest constant-factor route in pure Python, and exact for weights up to
2**62 because every arithmetic step stays on Python's unbounded integers.
"""

import os
import sys
from operator import itemgetter


def find_input_dir() -> str:
    """The grader mounts /input; a local run may point MAKEFUN_INPUT_DIR elsewhere."""
    return os.environ.get("MAKEFUN_INPUT_DIR", "/input")


def find_output_dir() -> str:
    """The grader mounts /output; a local run may point MAKEFUN_OUTPUT_DIR elsewhere."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def read_graph(path: str):
    """Return (n, edges) where edges is a list of (weight, u, v), weights as ints."""
    with open(path, "rb") as fh:
        data = fh.read()
    nums = list(map(int, data.split()))
    if len(nums) < 2:
        raise SystemExit("input holds no header")
    n, m = nums[0], nums[1]
    # u sits at 2+3i, v at 3+3i, w at 4+3i; w first so edges.sort() orders by weight.
    edges = list(zip(nums[4:4 + 3 * m:3], nums[2:2 + 3 * m:3], nums[3:3 + 3 * m:3]))
    if len(edges) != m:
        raise SystemExit("input holds %d edge lines, header says %d" % (len(edges), m))
    return n, edges


def mst_total(n: int, edges) -> int:
    """Exact MST total, or -1 when fewer than n-1 edges can join all vertices."""
    if n <= 1:
        return 0
    # Sort on the weight alone: with the equal weights this bounty's tests are full
    # of, comparing each pair's endpoints too (a plain tuple sort's tie-break) costs
    # time no answer needs, and the order among equal weights cannot change the total.
    edges.sort(key=itemgetter(0))
    parent = [-1] * n  # a root holds minus its component size; others hold their parent
    total = 0
    used = 0
    need = n - 1
    for w, u, v in edges:
        # find(u) with path halving, written out to keep the call overhead off the hot loop
        while parent[u] >= 0:
            p = parent[u]
            if parent[p] >= 0:
                parent[u] = parent[p]
            u = p
        while parent[v] >= 0:
            p = parent[v]
            if parent[p] >= 0:
                parent[v] = parent[p]
            v = p
        if u == v:
            continue
        # union by size: the larger component (more negative root) stays the root
        if parent[u] > parent[v]:
            u, v = v, u
        parent[u] += parent[v]
        parent[v] = u
        total += w
        used += 1
        if used == need:
            break
    return total if used == need else -1


def main() -> None:
    in_dir = find_input_dir()
    names = sorted(name for name in os.listdir(in_dir) if name.endswith(".in"))
    if not names:
        raise SystemExit("no .in file in " + in_dir)
    name = names[0]  # the harness puts exactly one test in the directory
    stem = name[:-3]
    n, edges = read_graph(os.path.join(in_dir, name))
    answer = mst_total(n, edges)
    out_dir = find_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w", encoding="ascii") as fh:
        fh.write(str(answer))
        fh.write("\n")


if __name__ == "__main__":
    sys.exit(main())
