# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/toirant/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142-repo/rank.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/toirant/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142-repo/reward.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the [64-Maze Blitz](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
bounty on make.fun: a fast Python 3.13 shortest-path solver for batches of
grid mazes. Free entry; the fastest solver that passes every hidden test
wins.

## What it does

`main.py` reads a batch of 2D grid mazes from `/input/<id>.in` and writes
one line per maze to `/output/<id>.out`: the minimum number of
4-directional steps from `S` to `E`, or `-1` when `E` cannot be reached.
Line 1 of the input is `T` (1–64); each maze starts with `R C` followed
by `R` rows of `C` characters (`.` open, `#` wall, `S` start, `E` exit).

## How it is fast

- Breadth-first search, layer by layer, over a flat grid padded with a
  one-cell wall border, so neighbours never need bounds checks.
- The grid is a single `bytearray`; a cell is marked visited by writing a
  wall into it in place — one array, one test per neighbour, no separate
  visited set, no coordinate tuples, no dictionaries or sets.
- Neighbours are checked inline (no per-cell tuple allocation), and the
  whole input is parsed with `bytes.split()`, which runs in C.
- Standard library only, no network.

## Local results

All three public examples pass byte-identical to the reference outputs
via the exact grader flow (one case mounted in `/input`, timed end to
end including interpreter start):

| case | result | wall time (local, Python 3.12) |
| --- | --- | --- |
| ex1-brief | pass | ~40 ms |
| ex2-edges | pass | ~40 ms |
| p1-practice (212k cells) | pass | ~85 ms |

A stress batch of 64 random 120×120 mazes (921,600 cells — 3.7× the
hidden-test cell cap) also matches an independent reference BFS and
runs in ~142 ms locally.

## License

MIT — see [LICENSE](LICENSE).
