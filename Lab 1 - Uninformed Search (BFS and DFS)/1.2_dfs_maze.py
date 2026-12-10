"""
1.2 A valid path through a maze with Depth-First Search

Aim: find one route from the start cell to the goal cell of a grid maze using
DFS, report it, and count the cells explored.

Method: the same loop as BFS with one change, the container is a stack. The
newest entry is taken first, so the search runs down one branch as far as it
can and only then returns to an older choice. The route it finds is valid but
not necessarily the shortest.

The neighbours are pushed in reverse order. The last one pushed is popped
first, so this makes DFS try right, then down, then left, then up, the same
priority as the list reads.

Usage: ./run 1.2                the sheet's start (0, 0) and goal (2, 0)
       ./run 1.2 0 0 4 4        start row, start column, goal row, goal column
"""
import sys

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


def dfs(maze, start, goal):
    """Return (path, cells explored). The path is empty if there is none."""
    stack = [(start, [start])]
    visited = {start}
    explored = 0
    while stack:
        (row, col), path = stack.pop()
        explored += 1
        if (row, col) == goal:
            return path, explored
        for dr, dc in reversed(DIRECTIONS):
            nxt = (row + dr, col + dc)
            if is_valid(maze, *nxt) and nxt not in visited:
                visited.add(nxt)
                stack.append((nxt, path + [nxt]))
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

    path, explored = dfs(MAZE, start, goal)
    print(f"Start {start}   Goal {goal}\n")
    draw(MAZE, start, goal, path)
    print(f"\nDFS path           : {path}")
    print(f"DFS nodes explored : {explored}")
    print(f"DFS moves          : {len(path) - 1}" if path else "DFS: No path found")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
