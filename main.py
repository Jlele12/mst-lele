"""Exact minimum spanning tree solver for make.fun's MST Blitz bounty.

Reads the single graph file in /input (first line: n m, then m lines of
u v w with 0-based vertices and 0 <= w < 2^62) and writes one line, the
exact MST total weight or -1 when the graph is not connected, to
/output/<same id>.out. Kruskal's algorithm on exact integers with
union-find (path halving, union by size), so ties among equal weights
cannot change the total and answers past 2^63 stay exact. No network,
no randomness, no clock reads: every run on the same input writes the
same bytes, so the two graded runs match.
"""
import os

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

names = [f for f in os.listdir(INPUT_DIR) if f.endswith(".in")]
name = names[0]
with open(os.path.join(INPUT_DIR, name), "rb") as fh:
    parts = fh.read().split()

n = int(parts[0])
m = int(parts[1])
vals = list(map(int, parts[2:2 + 3 * m]))
edges = sorted(zip(vals[2::3], vals[0::3], vals[1::3]))  # (w, u, v): ascending weight

parent = list(range(n))
rank = [0] * n

total = 0
used = 0
for w, u, v in edges:
    ru = u
    while parent[ru] != ru:
        parent[ru] = parent[parent[ru]]
        ru = parent[ru]
    rv = v
    while parent[rv] != rv:
        parent[rv] = parent[parent[rv]]
        rv = parent[rv]
    if ru == rv:
        continue
    if rank[ru] < rank[rv]:
        ru, rv = rv, ru
    parent[rv] = ru
    if rank[ru] == rank[rv]:
        rank[ru] += 1
    total += w
    used += 1
    if used == n - 1:
        break

answer = str(total) if used == n - 1 else ("-1" if n > 1 else "0")
with open(os.path.join(OUTPUT_DIR, name[:-3] + ".out"), "w", encoding="utf-8") as fh:
    fh.write(answer + "\n")
