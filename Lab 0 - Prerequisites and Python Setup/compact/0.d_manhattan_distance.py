"""
Lab 0, Q0.d  Manhattan distance between two grid cells

Idea: d = |r1 - r2| + |c1 - c2|, the number of up, down, left or right steps between them.

Output
  Distance: 7
"""
def manhattan(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])

print("Distance:", manhattan((1, 2), (4, 6)))
