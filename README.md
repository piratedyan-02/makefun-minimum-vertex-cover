[![make.fun](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![Rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/piratedyan-02/makefun-minimum-vertex-cover/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![Reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/piratedyan-02/makefun-minimum-vertex-cover/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

# Minimum Vertex Cover: Fast Exact Graph Kernel

Entry for the make.fun bounty **"Minimum Vertex Cover: Fast Exact Graph
Kernel"** ($2, https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd), by @piratedyan-02.
3 paid places ($1 / $0.60 / $0.40), free entry, closes 2026-12-18
08:00 WIB.

`main.py` (Python 3, standard library only) reads a batch of up to 64
undirected graphs (N <= 40) from stdin or `/input/<id>.in` and writes
the exact minimum vertex cover size per graph to stdout or
`/output/<id>.out`. Adjacency is held as int bitmasks; the solver
splits connected components, applies isolated-vertex and leaf
reductions, memoises on the remaining vertex mask, prunes with a
maximal-matching lower bound, and branches on a maximum-degree vertex
(take it, or take all its neighbours). Deterministic: no clock, no
randomness, no network.

MIT license.
