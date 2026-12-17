"""
Lab 2, Q2.1  Shortest route with BFS

Idea: Queue of (node, route). Take the oldest, add unseen neighbours at the
back. The first time the destination comes out, the route is shortest.

Output
  BFS route: ['A', 'B', 'C', 'H', 'N', 'O', 'T']
  Nodes explored: 20
  Roads: 6
"""
from collections import deque

city = {'A': ['B', 'F'], 'B': ['A', 'C', 'G'], 'C': ['B', 'D', 'H'], 'D': ['C', 'E', 'I'],
        'E': ['D', 'J'], 'F': ['A', 'G', 'K'], 'G': ['B', 'F', 'L', 'M'],
        'H': ['C', 'I', 'M', 'N'], 'I': ['D', 'H', 'J', 'N'], 'J': ['E', 'I', 'O'],
        'K': ['F', 'L', 'P'], 'L': ['G', 'K', 'M', 'Q'], 'M': ['G', 'H', 'L', 'N', 'R'],
        'N': ['H', 'I', 'M', 'O', 'S'], 'O': ['J', 'N', 'T'], 'P': ['K', 'Q'],
        'Q': ['L', 'P', 'R'], 'R': ['M', 'Q', 'S'], 'S': ['N', 'R', 'T'], 'T': ['O', 'S']}
source, goal = 'A', 'T'

q = deque([[source]])
seen = {source}
count = 0
route = []
while q:
    path = q.popleft()
    count += 1
    if path[-1] == goal:
        route = path
        break
    for n in city[path[-1]]:
        if n not in seen:
            seen.add(n)
            q.append(path + [n])

print("BFS route:", route)
print("Nodes explored:", count)
print("Roads:", len(route) - 1 if route else "no route")
