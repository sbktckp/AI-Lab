"""
1.3 Compare BFS and DFS

Aim: run both searches on the same maze with the same start and goal, and
compare the cells explored and the length of the path found.

Method: one function does both searches, because they differ only in which end
of the container the next cell comes from: the front for BFS (a queue), the
back for DFS (a stack). Writing it once guarantees that any difference in the
results comes from that choice and nothing else.

The table is printed for the sheet's goal and for a few others, since one
example is not enough to say which search explores fewer cells. A bar chart of
the sheet's case is saved to output/1.3_comparison.png.
"""
import os
from collections import deque

import matplotlib

if os.name != "nt" and not os.environ.get("DISPLAY"):
    matplotlib.use("Agg")  # no screen, as in a Codespace: save the image only
import matplotlib.pyplot as plt

MAZE = [
    [1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1],
    [1, 1, 1, 1, 1],
    [1, 0, 1, 0, 1],
    [1, 1, 1, 1, 1],
]
START = (0, 0)
DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # right, down, left, up


def is_valid(maze, row, col):
    return 0 <= row < len(maze) and 0 <= col < len(maze[0]) and maze[row][col] == 1


def search(maze, start, goal, method):
    """method is "bfs" or "dfs". Return (path, cells explored)."""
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


def main():
    print(f"Start {START}\n")
    print(f"  {'goal':<8}{'BFS explored':<14}{'BFS moves':<11}{'DFS explored':<14}{'DFS moves'}")
    for goal in [(2, 0), (4, 4), (0, 4), (4, 0)]:
        bfs_path, bfs_count = search(MAZE, START, goal, "bfs")
        dfs_path, dfs_count = search(MAZE, START, goal, "dfs")
        print(f"  {str(goal):<8}{bfs_count:<14}{len(bfs_path) - 1:<11}"
              f"{dfs_count:<14}{len(dfs_path) - 1}")

    goal = (2, 0)
    bfs_path, bfs_count = search(MAZE, START, goal, "bfs")
    dfs_path, dfs_count = search(MAZE, START, goal, "dfs")

    os.makedirs("output", exist_ok=True)
    figure, axes = plt.subplots(1, 2, figsize=(7, 3.5))
    for axis, title, values in (
        (axes[0], "Cells explored", [bfs_count, dfs_count]),
        (axes[1], "Moves in path", [len(bfs_path) - 1, len(dfs_path) - 1]),
    ):
        axis.bar_label(axis.bar(["BFS", "DFS"], values, color=["steelblue", "darkorange"]))
        axis.set_title(title)
    figure.suptitle(f"Start {START}, goal {goal}")
    figure.tight_layout()
    figure.savefig("output/1.3_comparison.png")
    print("\nChart saved to output/1.3_comparison.png")
    if matplotlib.get_backend().lower() != "agg":
        plt.show()


if __name__ == "__main__":
    main()
