"""
0.i Valid neighbour identification

Aim: for a given cell of the maze,
  a. list the four moves: up, down, left and right
  b. reject any move that leaves the grid or lands on a wall

Method: each move is a (row change, column change) pair. Add it to the cell,
then test the result in this order:
  1. is it inside the grid?  0 <= r < rows and 0 <= c < cols
  2. is it open?             maze[r][c] == 1
The order matters. Testing the wall first would index outside the list for
an edge cell, and maze[-1] does not even fail in Python, it silently reads
the last row, so a bad check gives wrong answers rather than an error.

This function is the "actions" part of every grid search in later labs:
BFS, DFS, UCS and A* all ask it where they can go next.

The maze is the one from 0.h, 1 for open and 0 for a wall.
"""

MAZE = [
    [1, 0, 1, 1, 1],
    [1, 0, 1, 0, 1],
    [1, 1, 1, 0, 1],
    [0, 0, 1, 0, 1],
    [1, 1, 1, 1, 1],
]

MOVES = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1),
}


def in_grid(grid, r, c):
    return 0 <= r < len(grid) and 0 <= c < len(grid[0])


def valid_neighbours(grid, cell, report=False):
    r, c = cell
    valid = []
    for move, (dr, dc) in MOVES.items():
        nr, nc = r + dr, c + dc
        if not in_grid(grid, nr, nc):
            verdict = "rejected, outside the grid"
        elif grid[nr][nc] == 0:
            verdict = "rejected, wall"
        else:
            verdict = "valid"
            valid.append((nr, nc))
        if report:
            print(f"    {move:<5} -> ({nr:>2}, {nc:>2})  {verdict}")
    return valid


def main():
    print("Maze (1 = open, 0 = wall)\n")
    for row in MAZE:
        print("  " + " ".join(str(c) for c in row))

    for cell in [(0, 0), (2, 2), (4, 4), (1, 1)]:
        r, c = cell
        print(f"\nCell {cell}")
        if MAZE[r][c] == 0:
            print("    this cell is itself a wall, a search would never stand here")
            continue
        valid = valid_neighbours(MAZE, cell, report=True)
        print(f"  valid neighbours: {valid}")


if __name__ == "__main__":
    main()
