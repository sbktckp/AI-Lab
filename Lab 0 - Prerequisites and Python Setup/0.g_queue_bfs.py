"""
0.g Queue with collections.deque, and why BFS uses a queue

Aim: implement enqueue and dequeue using collections.deque, then show that
breadth first search is driven by exactly that structure.

Method: append() adds at the back, popleft() removes from the front, both
O(1). A plain list would also work, but list.pop(0) shifts every remaining
element left, which is O(n) per dequeue. deque is a doubly linked block list
built for removing from both ends. Dequeuing an empty queue is an underflow
and is reported instead of raising.

BFS: keep a queue of discovered nodes. Dequeue the front, visit it, enqueue
its undiscovered neighbours at the back. FIFO means every node one edge from
the start is visited before any node two edges away, so the search spreads
out level by level. That is why BFS finds the path with the fewest edges in
an unweighted graph, which Lab 1 uses for the maze.

A node is marked as discovered when it is ENQUEUED, not when it is dequeued,
so it can never sit in the queue twice.
"""
from collections import deque


class Queue:
    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        if not self._items:
            return None
        return self._items.popleft()

    def is_empty(self):
        return not self._items

    def __repr__(self):
        return str(list(self._items))


def queue_demo():
    print("Enqueue and dequeue (front of the queue is on the left)\n")
    q = Queue()
    for item in "ABC":
        q.enqueue(item)
        print(f"  enqueue {item}  ->  {q}")
    for _ in range(4):
        item = q.dequeue()
        if item is None:
            print("  dequeue     ->  underflow, the queue is empty")
        else:
            print(f"  dequeue {item}  ->  {q}")


GRAPH = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": ["F"],
    "F": [],
}


def bfs(graph, start):
    level = {start: 0}
    order = []
    q = Queue()
    q.enqueue(start)
    print(f"\nBFS from {start}\n")
    print(f"  {'visited':<9}{'level':<7}{'queue after enqueuing neighbours'}")
    while not q.is_empty():
        node = q.dequeue()
        order.append(node)
        for nbr in graph[node]:
            if nbr not in level:
                level[nbr] = level[node] + 1
                q.enqueue(nbr)
        print(f"  {node:<9}{level[node]:<7}{q}")
    return order


if __name__ == "__main__":
    queue_demo()
    order = bfs(GRAPH, "A")
    print(f"\nBFS order: {' -> '.join(order)}")
