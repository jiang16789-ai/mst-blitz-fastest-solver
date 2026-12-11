# mst-blitz-fastest-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/jiang16789-ai/mst-blitz-fastest-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/jiang16789-ai/mst-blitz-fastest-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

An entry for make.fun's **Minimum Spanning Tree Blitz: Fastest Solver Wins** bounty.
The program reads one weighted graph from `/input/<id>.in`, writes the exact total
weight of its minimum spanning tree to `/output/<id>.out`, or `-1` when the graph is
not connected. Python 3.13 standard library only; nothing is installed, no network
is touched, standard input and standard output are never used.

## How it works

Kruskal over the edge list sorted by weight, with union-find stored as negative sizes
(a root holds minus its component size, every other vertex its parent), path halving on
both finds, and union by size. Weights and the running total stay on Python's unbounded
integers, so weights up to `2**62 - 1` and totals past `2**63` are exact; the brief's
largest test answers about `9.1e22`. Loops (`u == v`) fall out of the cycle test, and
repeated edges cost nothing beyond the sort.

## Run it

```sh
MAKEFUN_INPUT_DIR=examples/input MAKEFUN_OUTPUT_DIR=out python3 main.py
python3 test_examples.py        # diff every public example against the kit's reference
python3 random_check.py 400     # cross-check against an independent Prim solver
```

The grader mounts `/input` and `/output`; the two environment variables only move those
directories for a local run.

## What was measured (on this machine, Python 3.13)

- all 7 public examples and the practice test: answers equal the kit's reference, 0 failures
- 400 random small graphs (loops, repeated edges, weight `2**62 - 1`): agree with Prim
- 50,000 vertices / 100,000 edges, weights up to `2**62 - 1`: 0.07 s wall, 0.06 s user
- 27,720 vertices / 87,120 edges, weights 1-3 with many equal weights: 0.04 s wall
  (sorting on the weight alone, `itemgetter(0)`, cut this case from 0.06 s)
- a 49,800-vertex chain with rising weights plus 9,201 heavier edges: 0.04 s wall

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
