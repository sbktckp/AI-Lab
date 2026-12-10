# Lab 1: Uninformed Search (BFS and DFS)

**Live:** [smit.website/ai-lab/lab-1](https://smit.website/ai-lab/lab-1)

Find a route through a grid maze from a start cell to a goal cell. BFS finds the shortest route, DFS finds one valid route, and the two are compared by how many cells each explores.

| No. | Program | File | Input |
|-----|---------|------|-------|
| 1.1 | Shortest path with BFS | `1.1_bfs_maze.py` | optional, `r1 c1 r2 c2` after the command |
| 1.2 | A valid path with DFS | `1.2_dfs_maze.py` | optional, `r1 c1 r2 c2` after the command |
| 1.3 | Compare BFS and DFS | `1.3_compare_bfs_dfs.py` | none, saves `output/1.3_comparison.png` |
| 1.4 | The three practice cases of Step 11 | `1.4_practice_cases.py` | none |
| 1.5 | Animated view of both searches | `1.5_visualize_search.py` | optional, `r1 c1 r2 c2` after the command |

1.1 to 1.3 are the three tasks in the lab manual. 1.4 is the "practise independently" step of the solution sheet.

The notebook, [`24052326_1.ipynb`](24052326_1.ipynb), follows the sheet's blocks A to E, then draws both paths and works the practice cases. It is the file that gets submitted.

**Interactive version:** [smit.website/ai-lab/lab-1](https://smit.website/ai-lab/lab-1). Draw walls, drag the start and goal, and watch both searches.

## The maze

```
     0  1  2  3  4
0    S  .  .  .  .
1    .  #  #  #  .
2    G  .  .  .  .
3    .  #  .  #  .
4    .  .  .  .  .
```

`S` is the start (0, 0), `G` the goal (2, 0), `#` a wall. In the code 1 is open and 0 is a wall. Moves are tried in the order right, down, left, up, with no diagonals.

## Run in your Codespace terminal

One block per question. Copy, paste, done.

### 1.1 BFS

```bash
cd /workspaces/AI-Lab
./run 1.1              # path (0,0) (1,0) (2,0): 2 moves, 5 explored
./run 1.1 0 0 4 4      # your own start and goal
```

### 1.2 DFS

```bash
cd /workspaces/AI-Lab
./run 1.2              # all the way round the edge: 14 moves, 15 explored
./run 1.2 0 0 4 4      # 8 moves, 9 explored
```

A start or goal that is a wall or outside the maze is refused with a message.

### 1.3 Comparison

```bash
cd /workspaces/AI-Lab
./run 1.3
```

### 1.4 Practice cases

```bash
cd /workspaces/AI-Lab
./run 1.4
```

### 1.5 Watch the searches

```bash
cd /workspaces/AI-Lab
./run 1.5              # the sheet's case
./run 1.5 0 0 4 4      # your own start and goal
```

It saves `output/1.5_search.gif`, an animation of both searches exploring one cell at a time, and `output/1.5_search.png`, the last frame. Open either from the Explorer. The number in a cell is the turn on which it was explored. This one is an extra, not a task on the sheet, so it has no compact version.

### The compact versions

```bash
cd /workspaces/AI-Lab
./run compact/1.1
./run compact/1.2
./run compact/1.3
./run compact/1.4
```

## Results

| Case | BFS moves | BFS explored | DFS moves | DFS explored |
|------|-----------|--------------|-----------|--------------|
| Goal (2, 0), the sheet's case | 2 | 5 | 14 | 15 |
| Goal (4, 4) | 8 | 20 | 8 | 9 |
| Goal (0, 4) | 4 | 9 | 4 | 5 |
| Goal (4, 0) | 4 | 11 | 12 | 13 |
| Wall added at (0, 1), goal (2, 0) | 2 | 3 | 2 | 3 |
| `[[1, 0, 1]]`, goal (0, 2) | no path | 1 | no path | 1 |

## How each program works

### 1.1 Breadth-First Search

The queue holds pairs of (cell, path that reached it). Each turn removes the OLDEST pair with `popleft()`. If its cell is the goal, the path is returned. Otherwise every open neighbour not seen before is added at the back, with the path extended by one.

Oldest first means all cells 1 move from the start leave the queue before any cell 2 moves away. So the first time the goal comes out, no shorter route can exist. This holds because every move costs the same. With unequal costs it fails, which is why Lab 3 uses Uniform Cost Search.

A cell is marked visited when it is ADDED to the queue. Marking it only on removal lets two neighbours add the same cell twice.

`path + [nxt]` builds a new list, so each queue entry owns its own path. `path.append(nxt)` would change one list shared by several entries.

### 1.2 Depth-First Search

The same loop with a stack: `pop()` removes the NEWEST entry. The search keeps extending one branch and returns to older choices only when that branch is finished.

The neighbours are pushed in `reversed(DIRECTIONS)` order, up first and right last, so that right comes off first. On this maze that sends DFS along the top, down the right side and back along the bottom before it reaches a goal that was two moves away.

Change the order of `DIRECTIONS` and the DFS path changes. The BFS path length never does.

### 1.3 Comparison

One function does both, switching only between `popleft()` and `pop()`, so the difference in the results comes from that and nothing else.

The (4, 4) row is the one to remember. DFS explores 9 cells against 20 and still finds an 8 move path, because the goal happens to lie the way DFS goes first. DFS can be cheaper; it just promises nothing about the length of the path.

### 1.4 Practice cases

The wall case copies the maze with `[row[:] for row in maze]` before editing it. `maze[:]` alone copies only the outer list, so the rows would still be shared and the original maze would change too.

With no path, the container empties after the start cell and the search returns an empty path. `visited` is what guarantees this ends: each cell enters the container at most once.

## Complexity

For V open cells, each with at most 4 neighbours:

| | BFS | DFS |
|---|-----|-----|
| Time | O(V) | O(V) |
| Container and visited set | O(V) | O(V) |
| Shortest path | yes, when all moves cost the same | no |
| Finds a path if one exists | yes | yes, on a finite grid with a visited set |

These programs store a whole path with every entry, as the sheet does, which adds up to O(V^2) memory in the worst case. Storing only each cell's parent and rebuilding the path at the end brings it back to O(V).
