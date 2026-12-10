"""
Lab 1, Q1.3  Compare BFS and DFS

Idea: One function for both. Only the end of the container changes.
Print (moves, explored) for each.

Output
  BFS (moves, explored): (2, 5)
  DFS (moves, explored): (14, 15)
"""
from collections import deque

maze = [[1, 1, 1, 1, 1],
        [1, 0, 0, 0, 1],
        [1, 1, 1, 1, 1],
        [1, 0, 1, 0, 1],
        [1, 1, 1, 1, 1]]


def search(m, start, goal, bfs):
    q = deque([[start]])
    seen = {start}
    count = 0
    d = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    while q:
        path = q.popleft() if bfs else q.pop()
        count += 1
        if path[-1] == goal:
            return len(path) - 1, count
        for dr, dc in (d if bfs else d[::-1]):
            r, c = path[-1][0] + dr, path[-1][1] + dc
            if 0 <= r < len(m) and 0 <= c < len(m[0]) and m[r][c] == 1 and (r, c) not in seen:
                seen.add((r, c))
                q.append(path + [(r, c)])
    return "no path", count

print("BFS (moves, explored):", search(maze, (0, 0), (2, 0), True))
print("DFS (moves, explored):", search(maze, (0, 0), (2, 0), False))
