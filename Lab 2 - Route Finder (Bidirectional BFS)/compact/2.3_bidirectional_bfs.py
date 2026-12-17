"""
Lab 2, Q2.3  Bidirectional BFS

Idea: BFS from both ends, one level at a time, smaller side first. Each side
remembers its parents. When one side reaches a node the other has, join the
two halves.

Output
  Bidirectional route: ['A', 'B', 'C', 'H', 'N', 'O', 'T']
  Nodes explored: 12
  Roads: 6
"""
city = {'A': ['B', 'F'], 'B': ['A', 'C', 'G'], 'C': ['B', 'D', 'H'], 'D': ['C', 'E', 'I'],
        'E': ['D', 'J'], 'F': ['A', 'G', 'K'], 'G': ['B', 'F', 'L', 'M'],
        'H': ['C', 'I', 'M', 'N'], 'I': ['D', 'H', 'J', 'N'], 'J': ['E', 'I', 'O'],
        'K': ['F', 'L', 'P'], 'L': ['G', 'K', 'M', 'Q'], 'M': ['G', 'H', 'L', 'N', 'R'],
        'N': ['H', 'I', 'M', 'O', 'S'], 'O': ['J', 'N', 'T'], 'P': ['K', 'Q'],
        'Q': ['L', 'P', 'R'], 'R': ['M', 'Q', 'S'], 'S': ['N', 'R', 'T'], 'T': ['O', 'S']}
source, goal = 'A', 'T'


def path_to(parent, node):
    out = []
    while node is not None:
        out.append(node)
        node = parent[node]
    return out


fp, bp = {source: None}, {goal: None}      # parents of each side
ff, bf = [source], [goal]                  # frontiers
count = 0
route = []
while ff and bf and not route:
    fwd = len(ff) <= len(bf)
    front, mine, other = (ff, fp, bp) if fwd else (bf, bp, fp)
    nxt, met = [], []
    for u in front:
        count += 1
        for v in city[u]:
            if v not in mine:
                mine[v] = u
                nxt.append(v)
                if v in other:
                    met.append(v)
    if fwd:
        ff = nxt
    else:
        bf = nxt
    if met:   # finish the level, then take the shortest meeting
        route = min((path_to(fp, m)[::-1] + path_to(bp, m)[1:] for m in met), key=len)

print("Bidirectional route:", route)
print("Nodes explored:", count)
print("Roads:", len(route) - 1 if route else "no route")
