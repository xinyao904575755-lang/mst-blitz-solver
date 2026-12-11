[![Competition](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/xinyao904575755-lang/mst-blitz-solver/rank.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/xinyao904575755-lang/mst-blitz-solver/reward.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# MST Blitz Solver

An exact minimum-spanning-tree solver for the [Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) competition on make.fun. One Python 3.13 program, standard library only: read a weighted undirected graph, print the exact total weight of its minimum spanning tree, or `-1` when the graph is not connected.

## Algorithm

Kruskal's algorithm with a union-find (disjoint set) using iterative path halving and union by size — no recursion, so long chains cannot hit Python's recursion limit. Exact Python integers throughout: weights run to 2^62 − 1 and answers can pass 2^63, so nothing is ever rounded through floats or truncated to 64 bits.

Speed comes from keeping the hot paths in C:

- Input is tokenised and converted with `map(int, data.split())`, and the `(u, v, w)` triples are pulled lazily from that single iterator with `zip` and sorted by weight with `operator.itemgetter(2)` — no per-edge Python loop and no materialised list of all integers.
- The sort is Timsort over plain int tuples; the Kruskal loop stops as soon as `n − 1` edges are taken, so trailing edges are never examined.
- Two cheap early exits before any sorting: a one-vertex graph answers `0`, and `m < n − 1` proves disconnection (`-1`).

## Usage

Grading mode (as the competition runs it): the program reads the single file in `/input/<id>.in` and writes its answer to `/output/<id>.out`.

```sh
python3 main.py
```

Local mode (no `/input` present): read the graph from stdin, print the answer to stdout.

```sh
python3 main.py < graph.in
```

Input format: first line `n m` (vertices, edges); then `m` lines `u v w` with 0-based endpoints and integer weight `0 <= w < 2**62`. Loops and repeated edges are allowed and handled (loops never join the tree; repeated edges compete on weight). Output is one line: the MST total, or `-1`.

## Performance

Timed locally (Python 3.12, shared 1.5-CPU VM; the grader runs Python 3.13 with a 1.05–1.28 s cap per hidden test):

| Case | Size | Time |
| --- | --- | --- |
| Practice test (`p1`) | 17,600 vertices / 50,600 edges | 0.13 s |
| Max-size connected | 50,000 vertices / 100,000 edges | 0.23 s |
| Dense-like | 390 vertices / 77,865 edges | 0.12 s |
| Chain-like | 49,800 vertices / 59,000 edges | 0.28 s |
| Many equal weights | 27,720 vertices / 87,120 edges | 0.19 s |
| Disconnected | 49,800 vertices / 59,000 edges | 0.21 s |

All far below the per-test time caps.

## Correctness

- All 6 public examples pass, including loops, repeated edges, weight `0` and `2**62 − 1`, and an answer past 2^63.
- Hand-checked edge cases: single vertex (`0`), two vertices one edge, triangle, disconnected graph (`-1`), repeated edges (cheapest wins), loops, all-zero weights, isolated vertex.
- Cross-checked against an independent O(n²) Prim's-algorithm reference on 60 random small graphs (loops, repeated edges, zero / tiny / 2^53–2^54 / near-2^62 weights, disconnected shapes): all 60 agree.

## License

MIT — see [LICENSE](LICENSE).
