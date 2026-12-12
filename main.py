#!/usr/bin/env python3
# Sorting dominates: O(m log m); union-find is near-constant per edge.
"""MST Blitz solver (Kruskal + union-find).

Input (stdin):
    n m
    u v w        (m lines)
Nodes may be 0-indexed or 1-indexed; detected automatically.
Output: total MST weight on line 1 (-1 if disconnected),
then each chosen edge "u v w" on its own line.
"""
import sys


def solve() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if len(data) < 2:
        return
    n, m = data[0], data[1]
    nums = data[2:]
    edges = []
    lo = None
    for i in range(m):
        if 3 * i + 2 >= len(nums):
            break
        u, v, w = nums[3 * i], nums[3 * i + 1], nums[3 * i + 2]
        edges.append((w, u, v))
        lo = u if lo is None else min(lo, u, v)
    off = 1 if lo == 1 else 0
    edges.sort()
    parent = list(range(n))
    rank = [0] * n

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = 0
    chosen = []
    for w, u, v in edges:
        ru, rv = find(u - off), find(v - off)
        if ru == rv:
            continue
        if rank[ru] < rank[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        if rank[ru] == rank[rv]:
            rank[ru] += 1
        total += w
        chosen.append((u, v, w))
        if len(chosen) == n - 1:
            break
    if len(chosen) != n - 1:
        print(-1)
        return
    print(total)
    for u, v, w in chosen:
        print(u, v, w)


if __name__ == "__main__":
    solve()
