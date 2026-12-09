#!/usr/bin/env python3
"""64-Maze Blitz: fastest Python shortest-path solver.

Reads a batch of 2D grid mazes from /input/<id>.in and writes one line per
maze to /output/<id>.out: the minimum number of 4-directional steps from
'S' to 'E', or -1 when 'E' cannot be reached.

Method: breadth-first search, layer by layer, over a flat grid padded with
a one-cell wall border, so neighbours never need bounds checks.  The grid
is a bytearray ('#' = 35); a cell is marked visited by writing a wall
into it in place, which keeps one array and one test per neighbour
instead of a separate visited set.  Neighbours are checked inline,
without building a tuple per cell.  Parsing uses bytes.split(), which
runs in C and keeps the whole run far inside the 0.75 s cap.

Standard library only, no network.  If /input holds no case file (the
sample check in the bounty listing pipes through stdin/stdout), the
program falls back to reading stdin and printing the answers.
"""

import os
import sys

WALL = 35  # ord('#')
START = 83  # ord('S')
EXIT = 69  # ord('E')


def solve_one(grid, width, start, goal):
    """Shortest path length from start to goal on the padded flat grid.

    grid is a bytearray where WALL marks blocked cells; width is the
    padded row length (columns + 2).  Visited cells are overwritten with
    WALL as the search reaches them, so the grid is consumed by the
    search and must be rebuilt for each maze.  Returns -1 when the
    goal cannot be reached.
    """
    grid[start] = WALL  # start is visited from the outset
    frontier = [start]
    steps = 0
    while frontier:
        steps += 1
        nxt = []
        append = nxt.append
        for cell in frontier:
            # Left neighbour.
            nb = cell - 1
            if grid[nb] != WALL:
                if nb == goal:
                    return steps
                grid[nb] = WALL
                append(nb)
            # Right neighbour.
            nb = cell + 1
            if grid[nb] != WALL:
                if nb == goal:
                    return steps
                grid[nb] = WALL
                append(nb)
            # Upper neighbour.
            nb = cell - width
            if grid[nb] != WALL:
                if nb == goal:
                    return steps
                grid[nb] = WALL
                append(nb)
            # Lower neighbour.
            nb = cell + width
            if grid[nb] != WALL:
                if nb == goal:
                    return steps
                grid[nb] = WALL
                append(nb)
        frontier = nxt
    return -1


def solve_batch(data):
    """Solve every maze in one input batch; data is the raw file bytes."""
    tokens = data.split()
    if not tokens:
        return []
    pos = 0
    total = int(tokens[pos])
    pos += 1
    answers = []
    for _ in range(total):
        rows = int(tokens[pos])
        cols = int(tokens[pos + 1])
        pos += 2
        width = cols + 2
        # Flat grid with a one-cell wall border around the maze, so a
        # step off any edge lands on a wall instead of another row.
        grid = bytearray(b'#' * (width * (rows + 2)))
        start = -1
        goal = -1
        for r in range(rows):
            line = tokens[pos]
            pos += 1
            base = (r + 1) * width + 1
            grid[base:base + cols] = line
            s = line.find(b'S')
            if s >= 0:
                start = base + s
            e = line.find(b'E')
            if e >= 0:
                goal = base + e
        answers.append(str(solve_one(grid, width, start, goal)))
    return answers


def main():
    in_dir = '/input'
    out_dir = '/output'
    try:
        names = sorted(os.listdir(in_dir))
    except OSError:
        names = []
    cases = [n for n in names if n.endswith('.in')]
    if not cases:
        # No mounted case file: fall back to the stdin/stdout sample
        # check from the bounty listing.
        sys.stdout.write('\n'.join(solve_batch(sys.stdin.buffer.read())))
        sys.stdout.write('\n')
        return
    for name in cases:
        case_id = name[:-3]
        with open(os.path.join(in_dir, name), 'rb') as f:
            data = f.read()
        answers = solve_batch(data)
        out_path = os.path.join(out_dir, case_id + '.out')
        with open(out_path, 'w') as f:
            f.write('\n'.join(answers))
            f.write('\n')


if __name__ == '__main__':
    main()
