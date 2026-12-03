"""
Lab 0, Q0.f  Stack with a Python list, and DFS

Idea: append() pushes and pop() removes from the same end, so the last item in is the first out.

Output
  Stack: [10, 20, 30]
  Popped: 30
  Stack: [10, 20]
"""
stack = []
stack.append(10)
stack.append(20)
stack.append(30)
print("Stack:", stack)
print("Popped:", stack.pop())
print("Stack:", stack)
# DFS uses a stack: LIFO, so the newest node is explored first and the
# search goes deep along one branch before backtracking.
