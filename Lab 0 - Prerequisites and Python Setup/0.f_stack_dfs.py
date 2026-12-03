"""
0.f Stack with a Python list, and why DFS uses a stack

Aim: implement push and pop using a Python list, then show that depth first
search is driven by exactly that structure.

Method: the end of the list is the top of the stack. append() pushes and
pop() removes from the same end, both O(1). Popping an empty stack is an
underflow and is reported instead of raising.

DFS: keep a stack of nodes still to visit. Pop the top, visit it, push its
unvisited neighbours. Because the newest node is always taken next (LIFO), the
search keeps going deeper along one branch and only comes back, by popping,
when that branch has nothing new. That backtracking is the stack doing its
job. Recursive DFS works the same way, using the call stack instead.

Neighbours are pushed in reverse so they come off in the order they are
listed, which keeps the visit order the same as the recursive version.
"""


class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            return None
        return self._items.pop()

    def is_empty(self):
        return not self._items

    def __repr__(self):
        return str(self._items)


def stack_demo():
    print("Push and pop (top of the stack is on the right)\n")
    s = Stack()
    for item in "ABC":
        s.push(item)
        print(f"  push {item}  ->  {s}")
    for _ in range(4):
        item = s.pop()
        if item is None:
            print("  pop      ->  underflow, the stack is empty")
        else:
            print(f"  pop  {item}  ->  {s}")


GRAPH = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": ["F"],
    "F": [],
}


def dfs(graph, start):
    visited, order = set(), []
    stack = Stack()
    stack.push(start)
    print(f"\nDFS from {start}\n")
    print(f"  {'popped':<8}{'stack after pushing neighbours'}")
    while not stack.is_empty():
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        for nbr in reversed(graph[node]):
            if nbr not in visited:
                stack.push(nbr)
        print(f"  {node:<8}{stack}")
    return order


if __name__ == "__main__":
    stack_demo()
    order = dfs(GRAPH, "A")
    print(f"\nDFS order: {' -> '.join(order)}")
