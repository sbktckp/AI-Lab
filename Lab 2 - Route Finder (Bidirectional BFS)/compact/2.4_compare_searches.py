"""
Lab 2, Q2.4  Compare BFS, DFS and Bidirectional BFS

Idea: Run the three on the same trip. Print (explored, roads) for each.

Output
  BFS (explored, roads): (20, 6)
  DFS (explored, roads): (16, 7)
  Bidirectional (explored, roads): (12, 6)
"""
from collections import deque

city = {'A': ['B', 'F'], 'B': ['A', 'C', 'G'], 'C': ['B', 'D', 'H'], 'D': ['C', 'E', 'I'],
        'E': ['D', 'J'], 'F': ['A', 'G', 'K'], 'G': ['B', 'F', 'L', 'M'],
        'H': ['C', 'I', 'M', 'N'], 'I': ['D', 'H', 'J', 'N'], 'J': ['E', 'I', 'O'],
        'K': ['F', 'L', 'P'], 'L': ['G', 'K', 'M', 'Q'], 'M': ['G', 'H', 'L', 'N', 'R'],
        'N': ['H', 'I', 'M', 'O', 'S'], 'O': ['J', 'N', 'T'], 'P': ['K', 'Q'],
        'Q': ['L', 'P', 'R'], 'R': ['M', 'Q', 'S'], 'S': ['N', 'R', 'T'], 'T': ['O', 'S']}


def search(s, g, bfs):               # one function, BFS or DFS
    q = deque([[s]])
    seen = {s}
    count = 0
    while q:
        path = q.popleft() if bfs else q.pop()
        count += 1
        if path[-1] == g:
            return count, len(path) - 1
        for n in (city[path[-1]] if bfs else city[path[-1]][::-1]):
            if n not in seen:
                seen.add(n)
                q.append(path + [n])


def bidirectional(s, g):
    fp, bp = {s: None}, {g: None}
    ff, bf = [s], [g]
    count = 0
    while ff and bf:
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
        if met:
            def length(x, p):        # roads from x back to the start of side p
                n = 0
                while p[x] is not None:
                    x, n = p[x], n + 1
                return n
            return count, min(length(m, fp) + length(m, bp) for m in met)


print("BFS (explored, roads):", search('A', 'T', True))
print("DFS (explored, roads):", search('A', 'T', False))
print("Bidirectional (explored, roads):", bidirectional('A', 'T'))
