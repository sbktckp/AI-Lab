"""
Lab 0, Q0.g  Queue with collections.deque, and BFS

Idea: append() adds at the back and popleft() removes from the front, so the first item in is the first out.

Output
  Queue: [10, 20, 30]
  Dequeued: 10
  Queue: [20, 30]
"""
from collections import deque
q = deque()
q.append(10)
q.append(20)
q.append(30)
print("Queue:", list(q))
print("Dequeued:", q.popleft())
print("Queue:", list(q))
# BFS uses a queue: FIFO, so nodes are explored level by level and the
# first path found has the fewest edges.
