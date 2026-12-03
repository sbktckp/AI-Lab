"""
Lab 0, Q0.j  Graph as an adjacency list

Idea: A dictionary from each node to the list of nodes joined to it. One loop prints them all.

Output
  A -> ['B', 'C']
  B -> ['A', 'D']
  C -> ['A', 'D']
  D -> ['B', 'C']
"""
g = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D"], "D": ["B", "C"]}
for node in g:
    print(node, "->", g[node])
