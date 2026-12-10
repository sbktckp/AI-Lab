"""
1.4 The three practice cases from Step 11 of the sheet

Aim: see how the paths and the explored counts change when the goal moves,
when a wall is added, and when there is no path at all.

Method: each case is a (maze, start, goal) triple, run through both searches.
The original maze is copied before a wall is added, so "restore the original
maze" happens by itself and one case cannot affect the next.
"""
from collections import deque

MAZE = [
    [1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1],
    [1, 1, 1, 1, 1],
    [1, 0, 1, 0, 1],
    [1, 1, 1, 1, 1],
]
DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # right, down, left, up


def is_valid(maze, row, col):
    return 0 <= row < len(maze) and 0 <= col < len(maze[0]) and maze[row][col] == 1


def search(maze, start, goal, method):
    frontier = deque([(start, [start])])
    visited = {start}
    explored = 0
    moves = DIRECTIONS if method == "bfs" else DIRECTIONS[::-1]
    while frontier:
        (row, col), path = frontier.popleft() if method == "bfs" else frontier.pop()
        explored += 1
        if (row, col) == goal:
            return path, explored
        for dr, dc in moves:
            nxt = (row + dr, col + dc)
            if is_valid(maze, *nxt) and nxt not in visited:
                visited.add(nxt)
                frontier.append((nxt, path + [nxt]))
    return [], explored


def report(title, maze, start, goal):
    print(f"{title}\n  start {start}, goal {goal}")
    for method in ("bfs", "dfs"):
        path, explored = search(maze, start, goal, method)
        name = method.upper()
        if path:
            print(f"  {name}: {len(path) - 1} moves, {explored} explored")
            print(f"       {path}")
        else:
            print(f"  {name}: No path found, {explored} explored")
    print()


def main():
    report("Case 1: goal moved to (4, 4)", MAZE, (0, 0), (4, 4))

    walled = [row[:] for row in MAZE]  # copy, so MAZE itself is untouched
    walled[0][1] = 0
    report("Case 2: wall added at maze[0][1]", walled, (0, 0), (2, 0))

    report("Case 3: maze [[1, 0, 1]]", [[1, 0, 1]], (0, 0), (0, 2))


if __name__ == "__main__":
    main()
