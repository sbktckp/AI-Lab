"""
1.5 Watch BFS and DFS search the maze

Aim: show, side by side, the order in which BFS and DFS explore the maze and
the path each one ends up with.

Method: the same search as 1.3, which also records every cell as it is taken
out of the queue or stack. Each frame of the animation colours one more cell
in both mazes and numbers it with its turn. When a search reaches the goal,
its path is drawn on top.

Saves output/1.5_search.gif (the animation) and output/1.5_search.png (the
last frame). Neither needs a screen, so both work in a Codespace.

Usage: ./run 1.5                the sheet's start (0, 0) and goal (2, 0)
       ./run 1.5 0 0 4 4        start row, start column, goal row, goal column
"""
import os
import sys
from collections import deque

import matplotlib

if os.name != "nt" and not os.environ.get("DISPLAY"):
    matplotlib.use("Agg")  # no screen, as in a Codespace: save the files only
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.patches import Patch, Rectangle

MAZE = [
    [1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1],
    [1, 1, 1, 1, 1],
    [1, 0, 1, 0, 1],
    [1, 1, 1, 1, 1],
]
DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # right, down, left, up

COLOURS = {
    "wall": "#2f3640",
    "open": "#ffffff",
    "explored": "#a9d6f5",
    "current": "#ffa94d",
    "start": "#69db7c",
    "goal": "#ffd43b",
    "path": "#e03131",
}


def is_valid(maze, row, col):
    return 0 <= row < len(maze) and 0 <= col < len(maze[0]) and maze[row][col] == 1


def search(maze, start, goal, method):
    """Return (path, cells in the order they were explored)."""
    frontier = deque([(start, [start])])
    visited = {start}
    order = []
    moves = DIRECTIONS if method == "bfs" else DIRECTIONS[::-1]
    while frontier:
        (row, col), path = frontier.popleft() if method == "bfs" else frontier.pop()
        order.append((row, col))
        if (row, col) == goal:
            return path, order
        for dr, dc in moves:
            nxt = (row + dr, col + dc)
            if is_valid(maze, *nxt) and nxt not in visited:
                visited.add(nxt)
                frontier.append((nxt, path + [nxt]))
    return [], order


def draw(axis, name, start, goal, path, order, step):
    """Draw one maze as it looks after `step` cells have been explored."""
    axis.clear()
    rows, cols = len(MAZE), len(MAZE[0])
    shown = order[:step]
    finished = step >= len(order)

    for r in range(rows):
        for c in range(cols):
            cell = (r, c)
            if MAZE[r][c] == 0:
                colour = COLOURS["wall"]
            elif cell == start:
                colour = COLOURS["start"]
            elif cell == goal:
                colour = COLOURS["goal"]
            elif shown and cell == shown[-1] and not finished:
                colour = COLOURS["current"]
            elif cell in shown:
                colour = COLOURS["explored"]
            else:
                colour = COLOURS["open"]
            axis.add_patch(Rectangle((c, r), 1, 1, facecolor=colour, edgecolor="#868e96"))

    for turn, (r, c) in enumerate(shown, start=1):
        axis.text(c + 0.08, r + 0.08, str(turn), ha="left", va="top", fontsize=9)
    for letter, (r, c) in (("S", start), ("G", goal)):
        axis.text(c + 0.5, r + 0.5, letter, ha="center", va="center",
                  fontsize=18, weight="bold")

    if finished and path:
        axis.plot([c + 0.5 for r, c in path], [r + 0.5 for r, c in path],
                  color=COLOURS["path"], linewidth=4, alpha=0.7)

    status = f"explored {len(shown)}"
    if finished:
        status += f", path {len(path) - 1} moves" if path else ", no path"
    axis.set_title(f"{name}: {status}", fontsize=13)
    axis.set_xlim(0, cols)
    axis.set_ylim(rows, 0)  # row 0 at the top, as in the code
    axis.set_aspect("equal")
    axis.set_xticks([c + 0.5 for c in range(cols)], range(cols))
    axis.set_yticks([r + 0.5 for r in range(rows)], range(rows))
    axis.tick_params(length=0)


def main(argv):
    start, goal = (0, 0), (2, 0)
    if argv:
        try:
            r1, c1, r2, c2 = map(int, argv)
        except ValueError:
            print("Give four numbers: start_row start_col goal_row goal_col")
            return 1
        start, goal = (r1, c1), (r2, c2)
        if not (is_valid(MAZE, *start) and is_valid(MAZE, *goal)):
            print("Start and goal must be open cells inside the maze")
            return 1

    results = {name: search(MAZE, start, goal, name.lower()) for name in ("BFS", "DFS")}
    last = max(len(order) for _, order in results.values())

    figure, axes = plt.subplots(1, 2, figsize=(10, 5.6))
    figure.legend(
        handles=[Patch(facecolor=COLOURS[key], edgecolor="#868e96", label=label)
                 for key, label in (("start", "start"), ("goal", "goal"), ("wall", "wall"),
                                    ("current", "exploring now"), ("explored", "explored"),
                                    ("path", "path"))],
        loc="lower center", ncol=6, frameon=False)
    figure.suptitle(f"Maze search from {start} to {goal}", fontsize=15, weight="bold")
    figure.subplots_adjust(bottom=0.14, top=0.86, wspace=0.18)

    def frame(step):
        for axis, (name, (path, order)) in zip(axes, results.items()):
            draw(axis, name, start, goal, path, order, step)

    # Hold the finished picture for a few frames before the GIF loops.
    steps = list(range(1, last + 1)) + [last] * 6
    animation = FuncAnimation(figure, frame, frames=steps, interval=500)

    os.makedirs("output", exist_ok=True)
    print("Drawing the animation, this takes a few seconds...")
    animation.save("output/1.5_search.gif", writer=PillowWriter(fps=2))
    frame(last)
    figure.savefig("output/1.5_search.png", dpi=120)
    print("Saved output/1.5_search.gif and output/1.5_search.png")
    if matplotlib.get_backend().lower() != "agg":
        plt.show()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
