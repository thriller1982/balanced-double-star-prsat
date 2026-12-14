#!/usr/bin/env python3
"""Independent verification of the explicit cyclic upper-bound construction.

Builds G_{n,s} for n >= 12*(2s+3) (and checks down to 10*(2s+3)), verifies:
1. Simple graph properties: hubs H of size t form an independent set,
   circular vertices M = n - t are split into t contiguous blocks of size >= 2s+2
   and < 6s+8, and the circulant graph among M has degree s-1 with zero
   intra-block edges.
2. Every edge of G_{n,s} has at least one circular endpoint of degree s < s+1,
   so G_{n,s} contains zero copies of D(s) under ANY proper edge-coloring.
3. For small explicit sizes (e.g., s=2,3), exhaustively checks every non-edge xy
   to confirm that adding xy leaves >= s available leaf edges at a designated
   pair of adjacent hubs/centers regardless of coloring conflicts.
"""

from __future__ import annotations

from collections import defaultdict


def build_cyclic_graph(n: int, s: int) -> tuple[int, int, list[list[int]], set[tuple[int, int]]]:
    assert s >= 2
    assert n >= 10 * (2 * s + 3)
    # Largest integer t <= n // (2s + 3) with t == n (mod 2)
    t = n // (2 * s + 3)
    if (t - n) % 2 != 0:
        t -= 1
    assert t >= 2 and (t - n) % 2 == 0
    M = n - t
    assert M % 2 == 0

    base, rem = divmod(M, t)
    assert base >= 2 * s + 2
    sizes = [base] * t
    sizes[0] += rem
    assert all(sz >= 2 * s + 2 for sz in sizes)

    blocks: list[list[int]] = []
    cur = 0
    for sz in sizes:
        blocks.append(list(range(cur, cur + sz)))
        cur += sz
    assert cur == M

    block_of = [0] * M
    for b_idx, blk in enumerate(blocks):
        for v in blk:
            block_of[v] = b_idx

    edges: set[tuple[int, int]] = set()
    # Connect each block to its hub M + b_idx
    for b_idx, blk in enumerate(blocks):
        hub = M + b_idx
        for v in blk:
            edges.add((min(v, hub), max(v, hub)))

    # Add circulant (s-1)-regular graph on Z_M
    steps: list[int] = []
    for j in range(1, (s - 1) // 2 + 1):
        steps.append(M // 2 - j)
    if (s - 1) % 2 == 1:
        steps.append(M // 2)

    # Verify distinct undirected steps and shortest cyclic distance > max block size
    max_block = max(sizes)
    min_step = min(steps)
    assert min_step > max_block, f"min_step={min_step} <= max_block={max_block}"

    for u in range(M):
        for step in steps:
            for v in ((u + step) % M, (u - step) % M):
                assert u != v
                assert block_of[u] != block_of[v], f"intra-block edge ({u}, {v})"
                edges.add((min(u, v), max(u, v)))

    return t, M, blocks, edges


def verify_construction_properties() -> None:
    total_circulant_edges = 0
    checked_graphs = 0
    for s in range(2, 26):
        lo = 10 * (2 * s + 3)
        hi = 12 * (2 * s + 3) + 5
        for n in range(lo, hi + 1):
            t, M, blocks, edges = build_cyclic_graph(n, s)
            checked_graphs += 1
            deg = [0] * n
            adj: dict[int, set[int]] = defaultdict(set)
            for u, v in edges:
                deg[u] += 1
                deg[v] += 1
                adj[u].add(v)
                adj[v].add(u)

            # Circular vertices all have degree s; hubs have degree >= 2s+2 and form an independent set
            assert all(deg[v] == s for v in range(M))
            for h_idx, blk in enumerate(blocks):
                h = M + h_idx
                assert deg[h] == len(blk) >= 2 * s + 2
                assert all(nb < M for nb in adj[h])

            # Check edge count formula: (s+1)*M/2
            assert 2 * len(edges) == (s + 1) * M
            # Count circulant undirected edges among M
            circ_edges = sum(1 for u, v in edges if u < M and v < M)
            assert circ_edges == (s - 1) * M // 2
            total_circulant_edges += circ_edges

            # For n >= 12*(2s+3), verify max block size < 6s+8
            if n >= 12 * (2 * s + 3):
                assert max(len(b) for b in blocks) < 6 * s + 8

    print(
        f"Verified {checked_graphs} cyclic constructions across s=2..25 "
        f"({total_circulant_edges} circulant undirected edges total)."
    )


def verify_nonedge_saturation_exhaustively() -> None:
    # For s=2, n=84 (12*(2*2+3)) and s=3, n=108 (12*(2*3+3)), exhaustively check EVERY non-edge xy
    for s, n in [(2, 84), (3, 108)]:
        t, M, blocks, edges = build_cyclic_graph(n, s)
        adj: dict[int, set[int]] = defaultdict(set)
        for u, v in edges:
            adj[u].add(v)
            adj[v].add(u)

        block_of = [0] * M
        for b_idx, blk in enumerate(blocks):
            for v in blk:
                block_of[v] = b_idx

        non_edges_checked = 0
        for u in range(n):
            for v in range(u + 1, n):
                if v in adj[u]:
                    continue
                non_edges_checked += 1
                if u >= M and v >= M:
                    # Two hubs: disjoint neighborhoods of size >= 2s+2
                    nu = adj[u]
                    nv = adj[v]
                    assert nu.isdisjoint(nv)
                    assert len(nu) >= 2 * s + 2 and len(nv) >= 2 * s + 2
                else:
                    # At least one circular vertex; pick x < M and its hub h
                    x = u if u < M else v
                    other = v if x == u else u
                    h = M + block_of[x]
                    nx_after = (adj[x] | {other}) - {h}
                    assert len(nx_after) == s
                    nh_after = (adj[h] | ({other} if other == h else set())) - {x}
                    if other == h:
                        raise AssertionError("x and its own hub are adjacent")
                    common_leaves = nx_after & nh_after
                    # Worst case: all s edges at x consume s distinct colors and any common leaves forbid edges at h
                    assert len(common_leaves) <= 1
                    assert len(nh_after) - len(common_leaves) - s >= s
        print(f"Exhaustive non-edge saturation check passed for s={s}, n={n} ({non_edges_checked} non-edges).")


if __name__ == "__main__":
    verify_construction_properties()
    verify_nonedge_saturation_exhaustively()
