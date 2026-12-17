"""
Lab 2, Q2.2  A route with DFS

Idea: Same loop with a stack. pop() takes the newest, so one branch is
followed to its end. The route is valid, not necessarily shortest.

Output
  DFS route: ['A', 'B', 'C', 'D', 'E', 'J', 'O', 'T']
  Nodes explored: 16
  Roads: 7
"""
city = {'A': ['B', 'F'], 'B': ['A', 'C', 'G'], 'C': ['B', 'D', 'H'], 'D': ['C', 'E', 'I'],
        'E': ['D', 'J'], 'F': ['A', 'G', 'K'], 'G': ['B', 'F', 'L', 'M'],
        'H': ['C', 'I', 'M', 'N'], 'I': ['D', 'H', 'J', 'N'], 'J': ['E', 'I', 'O'],
        'K': ['F', 'L', 'P'], 'L': ['G', 'K', 'M', 'Q'], 'M': ['G', 'H', 'L', 'N', 'R'],
        'N': ['H', 'I', 'M', 'O', 'S'], 'O': ['J', 'N', 'T'], 'P': ['K', 'Q'],
        'Q': ['L', 'P', 'R'], 'R': ['M', 'Q', 'S'], 'S': ['N', 'R', 'T'], 'T': ['O', 'S']}
source, goal = 'A', 'T'

stack = [[source]]
seen = {source}
count = 0
route = []
while stack:
    path = stack.pop()
    count += 1
    if path[-1] == goal:
        route = path
        break
    for n in city[path[-1]][::-1]:
        if n not in seen:
            seen.add(n)
            stack.append(path + [n])

print("DFS route:", route)
print("Nodes explored:", count)
print("Roads:", len(route) - 1 if route else "no route")
