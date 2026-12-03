"""
0.h Binary maze as a two dimensional list

Aim: store a binary maze as a list of lists and print its rows and columns.

Method: maze[r][c] is the cell in row r, column c. The convention is the one
Lab 1 uses, 1 for an open cell and 0 for a wall, so the same maze can be
reused there. The number of rows is len(maze) and the number of columns is
len(maze[0]). Every row is checked to have that same length, because a list
of lists does not enforce a rectangle by itself.

The program prints the maze as numbers, then as a picture with # for walls,
then each row and each column on its own line. It also saves an image of the
maze to output/0.h_maze.png, and opens a window as well when there is a
screen to open it on.
"""
import os

import matplotlib

if os.name != "nt" and not os.environ.get("DISPLAY"):
    matplotlib.use("Agg")  # no screen, as in a Codespace: save the image only
import matplotlib.pyplot as plt

MAZE = [
    [1, 0, 1, 1, 1],
    [1, 0, 1, 0, 1],
    [1, 1, 1, 0, 1],
    [0, 0, 1, 0, 1],
    [1, 1, 1, 1, 1],
]


def check_rectangular(grid):
    width = len(grid[0])
    for r, row in enumerate(grid):
        if len(row) != width:
            raise ValueError(f"row {r} has {len(row)} cells, expected {width}")


def main():
    check_rectangular(MAZE)
    rows, cols = len(MAZE), len(MAZE[0])

    print("Maze (1 = open, 0 = wall)\n")
    for row in MAZE:
        print("  " + " ".join(str(c) for c in row))

    print("\nAs a picture (# = wall)\n")
    for row in MAZE:
        print("  " + " ".join("." if c else "#" for c in row))

    print(f"\nNumber of rows    : {rows}")
    print(f"Number of columns : {cols}")

    print("\nRows")
    for r in range(rows):
        print(f"  row {r}    : {MAZE[r]}")
    print("Columns")
    for c in range(cols):
        print(f"  column {c} : {[MAZE[r][c] for r in range(rows)]}")

    os.makedirs("output", exist_ok=True)
    plt.figure(figsize=(4, 4))
    plt.imshow(MAZE, cmap="gray")
    plt.xticks(range(cols))
    plt.yticks(range(rows))
    plt.title("Binary maze (black = wall)")
    plt.savefig("output/0.h_maze.png", bbox_inches="tight")
    print("\nImage saved to output/0.h_maze.png")
    if matplotlib.get_backend().lower() != "agg":
        plt.show()


if __name__ == "__main__":
    main()
