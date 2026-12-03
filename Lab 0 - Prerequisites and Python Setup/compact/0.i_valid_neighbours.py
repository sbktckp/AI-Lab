"""
Lab 0, Q0.i  Valid neighbours of a cell

Idea: Try the four moves. Keep a move only if it stays inside the grid and lands on a 1. Check the bounds first.

Output
  Neighbours of (1, 1): [(2, 1), (1, 0), (1, 2)]
  Neighbours of (0, 0): [(1, 0)]
"""
maze = [[1, 0, 1, 1],
        [1, 1, 1, 0],
        [0, 1, 0, 1],
        [1, 1, 1, 1]]

def neighbours(r, c):
    res = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]) and maze[nr][nc] == 1:
            res.append((nr, nc))
    return res

print("Neighbours of (1, 1):", neighbours(1, 1))
print("Neighbours of (0, 0):", neighbours(0, 0))
