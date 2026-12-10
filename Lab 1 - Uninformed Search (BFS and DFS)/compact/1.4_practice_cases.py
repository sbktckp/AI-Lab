"""
Lab 1, Q1.4  Practice cases of Step 11

Idea: Move the goal, add a wall, then try a maze with no path. Each line
is (moves, explored) for BFS then DFS.

Output
  Goal (4, 4): (8, 20) (8, 9)
  Wall at (0, 1): (2, 3) (2, 3)
  No path: ('no path', 1) ('no path', 1)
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

def show(name, m, start, goal):
    print(name, search(m, start, goal, True), search(m, start, goal, False))

show("Goal (4, 4):", maze, (0, 0), (4, 4))
walled = [row[:] for row in maze]
walled[0][1] = 0
show("Wall at (0, 1):", walled, (0, 0), (2, 0))
show("No path:", [[1, 0, 1]], (0, 0), (0, 2))
