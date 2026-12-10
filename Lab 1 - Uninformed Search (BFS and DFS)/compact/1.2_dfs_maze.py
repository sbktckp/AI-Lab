"""
Lab 1, Q1.2  A valid path with DFS

Idea: The same loop with a stack. Newest first goes deep down one
branch. Moves are listed in reverse so right is tried first.

Output
  DFS path: [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (1, 4), (2, 4), (3, 4), (4, 4), (4, 3), (4, 2), (4, 1), (4, 0), (3, 0), (2, 0)]
  Nodes explored: 15
  Moves: 14
"""
maze = [[1, 1, 1, 1, 1],
        [1, 0, 0, 0, 1],
        [1, 1, 1, 1, 1],
        [1, 0, 1, 0, 1],
        [1, 1, 1, 1, 1]]
start, goal = (0, 0), (2, 0)

q = [[start]]
seen = {start}
count = 0
while q:
    path = q.pop()
    r, c = path[-1]
    count += 1
    if (r, c) == goal:
        break
    for dr, dc in [(-1, 0), (0, -1), (1, 0), (0, 1)]:
        x, y = r + dr, c + dc
        if 0 <= x < 5 and 0 <= y < 5 and maze[x][y] == 1 and (x, y) not in seen:
            seen.add((x, y))
            q.append(path + [(x, y)])
else:
    path = []

print("DFS path:", path)
print("Nodes explored:", count)
print("Moves:", len(path) - 1 if path else "no path")
