"""
Lab 1, Q1.1  Shortest path with BFS

Idea: A queue of paths. First in, first out explores near cells first,
so the first path to the goal is shortest.

Output
  BFS path: [(0, 0), (1, 0), (2, 0)]
  Nodes explored: 5
  Moves: 2
"""
from collections import deque

maze = [[1, 1, 1, 1, 1],
        [1, 0, 0, 0, 1],
        [1, 1, 1, 1, 1],
        [1, 0, 1, 0, 1],
        [1, 1, 1, 1, 1]]
start, goal = (0, 0), (2, 0)

q = deque([[start]])
seen = {start}
count = 0
while q:
    path = q.popleft()
    r, c = path[-1]
    count += 1
    if (r, c) == goal:
        break
    for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        x, y = r + dr, c + dc
        if 0 <= x < 5 and 0 <= y < 5 and maze[x][y] == 1 and (x, y) not in seen:
            seen.add((x, y))
            q.append(path + [(x, y)])
else:
    path = []

print("BFS path:", path)
print("Nodes explored:", count)
print("Moves:", len(path) - 1 if path else "no path")
