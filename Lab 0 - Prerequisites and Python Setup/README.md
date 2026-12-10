# Lab 0: Prerequisites and Python Setup

**Live:** [smit.website/ai-lab/lab-0](https://smit.website/ai-lab/lab-0)

Assignment 0 of the AI Lab, the warm up before the search labs. Every question here is a piece that Lab 1 onwards builds on: the stack behind DFS, the queue behind BFS, a maze stored as a grid, the moves allowed from a cell, and a graph stored as an adjacency list.

| No. | Program | File | Input |
|-----|---------|------|-------|
| 0.0 | Software setup check | `0.0_setup_check.py` | none |
| 0.a | Name, roll number, section, Python version | `0.a_student_details.py` | none |
| 0.b | Positive, negative or zero | `0.b_sign_check.py` | keyboard |
| 0.c | First n Fibonacci numbers | `0.c_fibonacci.py` | keyboard |
| 0.d | Manhattan distance between two cells | `0.d_manhattan_distance.py` | optional, four numbers after the command |
| 0.e | Max, min and average without NumPy | `0.e_list_stats.py` | optional, numbers after the command |
| 0.f | Stack with a list, and why DFS uses a stack | `0.f_stack_dfs.py` | none |
| 0.g | Queue with `deque`, and why BFS uses a queue | `0.g_queue_bfs.py` | none |
| 0.h | Binary maze as a 2D list | `0.h_binary_maze.py` | none, saves `output/0.h_maze.png` |
| 0.i | Valid neighbour identification | `0.i_valid_neighbours.py` | none |
| 0.j | Graph as an adjacency list | `0.j_adjacency_list.py` | none, saves `output/0.j_graph.png` |

All eleven are also in one notebook, [`24052326_Group 36.ipynb`](24052326_Group%2036.ipynb), which is the file that gets submitted.

The sheet labels its questions (a) to (j), so the files are 0.a to 0.j. The setup test that comes before them is 0.0.

## Run in your Codespace terminal

One block per question. Copy, paste, done.

### 0.0 Setup check

```bash
cd /workspaces/AI-Lab
./run 0.0
```

Prints the version of NumPy, Matplotlib and NetworkX, then `AI Laboratory setup is complete.` A missing library is named, with the pip command for it.

### 0.a Student details

```bash
cd /workspaces/AI-Lab
./run 0.a
```

### 0.b Positive, negative or zero

```bash
cd /workspaces/AI-Lab
./run 0.b
```

Type `-7` and it answers `-7 is negative`. Try `0`, `-0`, `2.5`, `abc` and `nan` as well; each one is handled on purpose.

### 0.c Fibonacci

```bash
cd /workspaces/AI-Lab
./run 0.c
```

Type `10`. The answer is `0 1 1 2 3 5 8 13 21 34`.

### 0.d Manhattan distance

```bash
cd /workspaces/AI-Lab
./run 0.d              # four sample pairs
./run 0.d 1 2 4 6      # your own pair: r1 c1 r2 c2, answers 7
```

### 0.e Max, min and average

```bash
cd /workspaces/AI-Lab
./run 0.e              # the sample list, answers 89, 3, 33.62
./run 0.e -4 -9 -1     # your own list, answers -1, -9, -4.67
```

### 0.f Stack and DFS

```bash
cd /workspaces/AI-Lab
./run 0.f
```

Pushes A, B, C, pops four times so the last pop shows the underflow, then runs DFS from A and prints the stack after every step. The visit order is `A B D E F C`.

### 0.g Queue and BFS

```bash
cd /workspaces/AI-Lab
./run 0.g
```

Same shape as 0.f with a queue, then BFS from A with the level of every node. The visit order is `A B C D E F`.

### 0.h Binary maze

```bash
cd /workspaces/AI-Lab
./run 0.h
```

Prints the 5 x 5 maze, every row, every column, and saves a picture to `output/0.h_maze.png`.

### 0.i Valid neighbours

```bash
cd /workspaces/AI-Lab
./run 0.i
```

Checks four cells. For (0, 0) only `down` survives: up and left leave the grid and right is a wall. (1, 1) is itself a wall and is reported as such.

### 0.j Adjacency list

```bash
cd /workspaces/AI-Lab
./run 0.j
```

Prints every node's neighbours, the degree of each node, and saves a drawing to `output/0.j_graph.png`.

### The compact versions

Same numbers with `compact/` in front, same inputs:

```bash
cd /workspaces/AI-Lab
./run compact/0.b
./run compact/0.i
```

### Without the run script

```bash
cd "/workspaces/AI-Lab/Lab 0 - Prerequisites and Python Setup"
python 0.i_valid_neighbours.py
```

Stay inside the folder, so the images land in this folder's `output/`.

## How each program works

### 0.0 Setup check

The sheet's test is four lines: three imports and a print. If the print appears, the imports worked. The full version imports each library by name in a loop instead, so a missing one is reported by name and the others are still checked, rather than the first failure stopping everything with a traceback.

### 0.a Student details

The interesting line is the version. `sys.version_info` is read at run time, so it reports the interpreter that actually ran the file. With more than one Python installed, which is common on Windows, that is the only way to be sure which one the editor picked, and the wrong one is the usual reason for a `ModuleNotFoundError` on a library you know you installed.

### 0.b Positive, negative or zero

Two comparisons, and whatever is left over is zero. `float()` parses the text so `2.5` and `-7` are both accepted, and `-0` correctly comes out as zero because `-0.0 == 0` in Python.

The trap is `nan`. `float("nan")` is a valid float, but every comparison with it is false, so it slips past `> 0` and `< 0` and lands in the zero branch. The full version checks `math.isnan` first. The compact one does not, which is listed in its README.

### 0.c Fibonacci

Each term is the sum of the two before it, so only the last two need to be kept. The pair slides forward one step at a time: `a, b = b, a + b`. Python evaluates the whole right side before assigning, which is what lets this swap work without a temporary variable.

That is O(n). The recursive definition `fib(n) = fib(n-1) + fib(n-2)` recomputes the same terms again and again and is O(2^n); n = 40 already takes seconds. Python integers never overflow, so n = 100 prints exact values.

The full version is a generator, so it hands out one term at a time and never builds a list it does not need.

### 0.d Manhattan distance

`|r1 - r2| + |c1 - c2|`. On a grid where you can only move up, down, left or right, that is exactly the number of steps between two cells when nothing is in the way. The name comes from walking city blocks: you cannot cut diagonally through the buildings.

It never overestimates the real path length, since walls can only make a path longer. That property, admissibility, is why it becomes the A* heuristic in Labs 4 to 6 and in the 8-puzzle.

### 0.e Max, min and average

One loop does all three. The detail that matters is the seed: the maximum and minimum start as the FIRST element, not as 0. Seeding the maximum with 0 reports 0 for the list `-4 -9 -1`, a number that is not even in the list. `./run 0.e -4 -9 -1` shows the right answer, -1.

`max()`, `min()` and `sum()` would also avoid NumPy, but they walk the list three times and hide the comparisons the question is asking you to write.

### 0.f Stack, and why DFS uses one

The end of a Python list is the top of the stack. `append()` pushes and `pop()` takes from the same end, both O(1). Popping an empty stack is an underflow.

A stack is last in, first out, and that is exactly the behaviour depth first search needs. DFS always continues from the node it found most recently, so it runs as deep as it can down one branch. When that branch has nothing new, the next pop gives back an older node, which is the search backing up to the last fork. Nothing extra is needed for backtracking; the stack is the backtracking.

The trace makes this visible. After visiting A the stack is `[C, B]`; B comes off first and pushes D and E on top of C, so C waits at the bottom until everything under B is done. C is visited last.

Recursive DFS uses the same idea with the call stack doing the work, which is why very deep recursive searches hit Python's recursion limit.

### 0.g Queue, and why BFS uses one

`collections.deque` adds at the back with `append()` and removes from the front with `popleft()`, both O(1). A list would work but `list.pop(0)` shifts every element left, O(n) per removal, which adds up in a large search.

A queue is first in, first out. BFS puts newly found nodes at the back, so everything one edge from the start is taken out before anything two edges away. The search spreads out in rings, level by level, which the trace shows in its level column. That is why the first time BFS reaches a node, it has found the path with the fewest edges, and why Lab 1 uses BFS for the shortest path through the maze.

Nodes are marked as seen when they are enqueued, not when they are dequeued. Marking late lets the same node be queued twice by two different parents.

### 0.h Binary maze

`maze[r][c]` is row r, column c. The rows are the inner lists, so `len(maze)` is the number of rows and `len(maze[0])` the number of columns. A column is not stored anywhere directly; it is collected with `[maze[r][c] for r in range(rows)]`.

The sheet says "print its rows and columns", which could mean the counts or the contents, so the program prints both.

The values follow Lab 1: 1 for an open cell, 0 for a wall. A list of lists does not force every row to be the same length, so the full version checks that before trusting `len(maze[0])`.

### 0.i Valid neighbours

Each move is a change in row and column: up is (-1, 0), down (1, 0), left (0, -1), right (0, 1). Add it to the cell, then reject the result if it is outside the grid, then reject it if it is a wall.

The order of those two checks is the point of the question. Python allows negative indices, so `maze[-1]` does not fail, it quietly reads the LAST row. Checking for a wall before checking the bounds gives wrong answers for every cell on the top or left edge instead of an error. With the bounds first, `and` short circuits and the wall check never runs on an index outside the grid.

This function is the "actions" step of every grid search in the course. BFS, DFS, UCS and A* all call it to ask where they can go next.

### 0.j Adjacency list

A dictionary from each node to the list of nodes joined to it. Printing every node's neighbours is one loop over the dictionary.

The graph is undirected, so every edge has to be written twice, B under A and A under B. Forgetting one side makes the graph directed without any error, so the full version checks for it. The number of edges is the total length of all the lists divided by two for the same reason.

An adjacency list stores V + 2E entries. A V x V adjacency matrix stores V^2 whatever the number of edges, so for the sparse graphs search problems produce, the list is the normal choice. Lab 2 builds its city map the same way.

## Complexity

| No. | Full version | Compact version |
|-----|--------------|-----------------|
| 0.c | O(n) time, O(1) space, generator | O(n) time, O(1) space |
| 0.d | O(1) | O(1) |
| 0.e | O(n) time, one pass | O(n) time, one pass |
| 0.f | push and pop O(1); DFS O(V + E) | push and pop O(1) |
| 0.g | enqueue and dequeue O(1); BFS O(V + E) | enqueue and dequeue O(1) |
| 0.h | O(rows x cols) to print | O(rows x cols) |
| 0.i | O(1) per cell, four moves | O(1) per cell |
| 0.j | O(V + E) to print and check | O(V + E) |
