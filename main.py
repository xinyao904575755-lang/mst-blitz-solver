"""Minimum Spanning Tree solver (Kruskal + union-find).

Reads one undirected weighted graph and writes the exact total weight of
its minimum spanning tree, or -1 when the graph is not connected.

Grading mode (make.fun): reads the single file in /input/<id>.in and writes
the answer to /output/<id>.out. Local mode: reads stdin, writes stdout.

Input format: first line n m (vertices, edges); then m lines "u v w" with
0-based endpoints and integer weight 0 <= w < 2**62. n >= 1; m may be 0.
A one-vertex graph is connected and its answer is 0. Loops and repeated
edges may occur. The answer can exceed 2**63, so it is kept as an exact
Python integer and written in full.
"""

import os
import sys
from operator import itemgetter

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def mst_total(data):
    """Return the exact MST total weight, or -1 if disconnected."""
    # Parse lazily: map(int, ...) converts tokens in C, and zip pulls
    # (u, v, w) triples straight from the one iterator, so no per-edge
    # Python loop and no materialised list of all ints is needed.
    it = map(int, data.split())
    try:
        n = next(it)
        m = next(it)
    except StopIteration:
        return -1
    if n == 1:
        return 0
    if m < n - 1:
        # A connected graph on n vertices needs at least n - 1 edges.
        return -1

    # Sort the triples by weight (itemgetter(2) runs in C).
    edges = sorted(zip(it, it, it), key=itemgetter(2))

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1

    for u, v, w in edges:
        if u == v:
            continue  # a loop can never join the tree
        # Find u's root with path halving (iterative: no recursion limit).
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        # Find v's root with path halving.
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            # Union by size: attach the smaller tree under the larger.
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    if os.path.isdir(INPUT_DIR):
        names = os.listdir(INPUT_DIR)
        if names:
            name = names[0]
            with open(os.path.join(INPUT_DIR, name), "rb") as f:
                data = f.read()
            answer = mst_total(data)
            os.makedirs(OUTPUT_DIR, exist_ok=True)
            stem = name[:-3] if name.endswith(".in") else name
            with open(os.path.join(OUTPUT_DIR, stem + ".out"), "w") as f:
                f.write(str(answer) + "\n")
            return
    # No /input file: local mode, stdin -> stdout.
    sys.stdout.write(str(mst_total(sys.stdin.buffer.read())) + "\n")


if __name__ == "__main__":
    main()
