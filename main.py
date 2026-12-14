#!/usr/bin/env python3
"""Exact minimum vertex cover size for a batch of undirected graphs.

Entry for the make.fun bounty "Minimum Vertex Cover: Fast Exact Graph
Kernel" ($2, https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd),
by @piratedyan-02. Python 3 standard library only, no network.
Reads T then T graphs (N M, then M edges) from stdin, or from files in
/input/<id>.in writing /output/<id>.out. One integer per graph.

Method: adjacency as int bitmasks; split into connected components;
branch-and-reduce with isolated-vertex and leaf reductions, a maximal
matching lower bound, memoisation on the remaining vertex mask, and
branching on a maximum-degree vertex (take it, or take all its
neighbours). Deterministic: no clock, no randomness.
"""
import os
import sys
from pathlib import Path


def cover_size(adj, n):
    full = (1 << n) - 1
    # Drop isolated vertices up front.
    mask = 0
    for v in range(n):
        if adj[v]:
            mask |= 1 << v
    cache = {}

    def components(m):
        comps = []
        while m:
            seed = m & -m
            comp = seed
            frontier = seed
            while frontier:
                nxt = 0
                f = frontier
                while f:
                    b = f & -f
                    nxt |= adj[b.bit_length() - 1]
                    f ^= b
                frontier = nxt & m & ~comp
                comp |= frontier
            comps.append(comp)
            m &= ~comp
        return comps

    def matching_lb(m):
        used = 0
        cnt = 0
        mm = m
        while mm:
            b = mm & -mm
            v = b.bit_length() - 1
            nbrs = adj[v] & m & ~used & ~b
            if nbrs:
                u = nbrs & -nbrs
                used |= b | u
                cnt += 1
            mm &= ~b
        return cnt

    def solve(m):
        # Reductions: isolated out; leaf -> take its neighbour.
        taken = 0
        while True:
            changed = False
            mm = m
            while mm:
                b = mm & -mm
                v = b.bit_length() - 1
                nbrs = adj[v] & m
                if not nbrs:
                    m &= ~b
                    changed = True
                elif nbrs & (nbrs - 1) == 0:
                    # leaf v: some optimum contains its sole neighbour
                    u_bit = nbrs
                    taken += 1
                    m &= ~u_bit
                    # neighbours of u become possibly isolated; loop cleans
                    changed = True
                    break
                mm &= ~b
            if not changed:
                break
        if not m:
            return taken
        hit = cache.get(m)
        if hit is not None:
            return taken + hit
        comps = components(m)
        if len(comps) > 1:
            total = sum(solve(c) for c in comps)
            cache[m] = total
            return taken + total
        # Branch on a maximum-degree vertex.
        best_v, best_deg = -1, -1
        mm = m
        while mm:
            b = mm & -mm
            v = b.bit_length() - 1
            deg = (adj[v] & m).bit_count()
            if deg > best_deg:
                best_v, best_deg = v, deg
            mm &= ~b
        v_bit = 1 << best_v
        nbrs = adj[best_v] & m
        # Option A: take v. Option B: leave v, take all its neighbours.
        # Try the option with the larger immediate reduction first and
        # prune the other with the matching lower bound when possible.
        a_mask = m & ~v_bit
        b_mask = m & ~v_bit & ~nbrs
        a_cost = 1 + solve(a_mask)
        if nbrs.bit_count() + matching_lb(b_mask) < a_cost:
            b_cost = nbrs.bit_count() + solve(b_mask)
            result = a_cost if a_cost < b_cost else b_cost
        else:
            result = a_cost
        cache[m] = result
        return taken + result

    return solve(mask & full)


def solve_text(text):
    data = list(map(int, text.split()))
    if not data:
        return ""
    t = data[0]
    i = 1
    out = []
    for _ in range(t):
        if i + 1 >= len(data):
            break
        n, m = data[i], data[i + 1]
        i += 2
        adj = [0] * n
        for _ in range(m):
            if i + 1 >= len(data):
                break
            u, v = data[i], data[i + 1]
            i += 2
            if 0 <= u < n and 0 <= v < n and u != v:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        out.append(str(cover_size(adj, n)))
    return "\n".join(out) + ("\n" if out else "")


def main():
    in_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    files = sorted(in_dir.glob("*.in")) if in_dir.is_dir() else []
    if files:
        out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
        out_dir.mkdir(parents=True, exist_ok=True)
        for f in files:
            (out_dir / (f.stem + ".out")).write_text(
                solve_text(f.read_text(encoding="utf-8")), encoding="utf-8")
        return
    sys.stdout.write(solve_text(sys.stdin.read()))


if __name__ == "__main__":
    main()
