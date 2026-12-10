"""
1.1 Shortest path through a maze with Breadth-First Search

Aim: find a route from the start cell to the goal cell of a grid maze using
BFS, report it, and count the cells explored.

Method: a queue holds (cell, path to that cell). Take the oldest entry, and if
it is the goal, stop. Otherwise add every open, undiscovered neighbour to the
back of the queue. First in, first out means cells are explored in order of
distance from the start, so the first path that reaches the goal is a shortest
one. 1 is an open cell and 0 is a wall.

Usage: ./run 1.1                the sheet's start (0, 0) and goal (2, 0)
       ./run 1.1 0 0 4 4        start row, start column, goal row, goal column
"""
import sys
from collections import deque

MAZE = [
    [1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1],
    [1, 1, 1, 1, 1],
    [1, 0, 1, 0, 1],
    [1, 1, 1, 1, 1],
]
START = (0, 0)
GOAL = (2, 0)
DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # right, down, left, up


def is_valid(maze, row, col):
    """Inside the maze first, then not a wall. The order matters."""
    return 0 <= row < len(maze) and 0 <= col < len(maze[0]) and maze[row][col] == 1


def bfs(maze, start, goal):
    """Return (path, cells explored). The path is empty if there is none."""
    queue = deque([(start, [start])])
    visited = {start}
    explored = 0
    while queue:
        (row, col), path = queue.popleft()
        explored += 1
        if (row, col) == goal:
            return path, explored
        for dr, dc in DIRECTIONS:
            nxt = (row + dr, col + dc)
            if is_valid(maze, *nxt) and nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, path + [nxt]))
    return [], explored


def draw(maze, start, goal, path):
    on_path = set(path)
    for r, row in enumerate(maze):
        cells = []
        for c, value in enumerate(row):
            if (r, c) == start:
                cells.append("S")
            elif (r, c) == goal:
                cells.append("G")
            elif value == 0:
                cells.append("#")
            else:
                cells.append("*" if (r, c) in on_path else ".")
        print("  " + " ".join(cells))


def read_cells(argv):
    """Start and goal from the command line, or the sheet's defaults."""
    if not argv:
        return START, GOAL
    if len(argv) != 4:
        raise ValueError("give four numbers: start_row start_col goal_row goal_col")
    r1, c1, r2, c2 = map(int, argv)
    for name, cell in (("start", (r1, c1)), ("goal", (r2, c2))):
        if not is_valid(MAZE, *cell):
            raise ValueError(f"{name} {cell} is a wall or outside the maze")
    return (r1, c1), (r2, c2)


def main(argv):
    try:
        start, goal = read_cells(argv)
    except ValueError as error:
        print(error)
        return 1

    path, explored = bfs(MAZE, start, goal)
    print(f"Start {start}   Goal {goal}\n")
    draw(MAZE, start, goal, path)
    print(f"\nBFS path           : {path}")
    print(f"BFS nodes explored : {explored}")
    print(f"BFS moves          : {len(path) - 1}" if path else "BFS: No path found")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
