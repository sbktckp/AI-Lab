# Lab 2: Route Finder using Bi-directional BFS

**Live:** [smit.website/ai-lab/lab-2](https://smit.website/ai-lab/lab-2)

Find the shortest route between two places on a city map stored as a graph. Bi-directional BFS searches from both ends at once, and is compared with standard BFS and DFS by how many intersections each explores.

| No. | Program | File | Input |
|-----|---------|------|-------|
| 2.1 | Shortest route with BFS | `2.1_bfs_route.py` | optional, `source destination` after the command |
| 2.2 | A route with DFS | `2.2_dfs_route.py` | optional, `source destination` |
| 2.3 | Bi-directional BFS | `2.3_bidirectional_bfs.py` | optional, `source destination` |
| 2.4 | Compare the three | `2.4_compare_searches.py` | none, saves `output/2.4_comparison.png` |
| 2.5 | Draw the search with NetworkX | `2.5_visualize_search.py` | optional, `source destination`, saves a PNG and a GIF |

2.1 to 2.3 are the first two tasks in the lab manual, 2.4 is the comparison, and 2.5 is the NetworkX visualisation the third task asks for.

The notebook, [`24052326_2.ipynb`](24052326_2.ipynb), builds the map, runs the three searches, draws them with NetworkX, compares five trips and all 380, and works the edge cases. It is the file that gets submitted.

**Interactive version:** [smit.website/ai-lab/lab-2](https://smit.website/ai-lab/lab-2). Pick any source and destination and watch all three searches on the same map, then play the delivery game: ride a parcel to the flag in as few roads as BFS, alone or with two couriers meeting in the middle.

## The map

Twenty intersections, A to T, on a 5 by 4 block, with 32 roads. Every road goes both ways.

```
A - B - C - D - E
|   |   |   |   |
F - G   H - I - J
|   | \ | \ |   |
K - L - M - N - O
|   |   |   |   |
P - Q - R - S - T
```

The diagonals are G to M and H to N. It is stored as an adjacency list, built from the list of roads at the top of each file. Neighbours are sorted alphabetically, so the output never changes.

## Run in your Codespace terminal

```bash
cd /workspaces/AI-Lab
./run 2.1              # A to T: 6 roads, 20 explored
./run 2.2              # A to T: 7 roads, 16 explored
./run 2.3              # A to T: 6 roads, 12 explored
./run 2.4
./run 2.5
./run 2.3 F E          # your own source and destination
```

A name that is not on the map is refused with a message. On a machine with a screen, 2.4 and 2.5 also open the figure; close it to finish.

The compact versions:

```bash
./run compact/2.1
./run compact/2.2
./run compact/2.3
./run compact/2.4
./run compact/2.5
```

## Results

Intersections explored, then roads in the route.

| Trip | BFS | DFS | Bi-directional |
|------|-----|-----|----------------|
| A to B | 2 / 1 | 2 / 1 | 1 / 1 |
| F to E | 18 / 5 | 6 / 5 | 10 / 5 |
| A to O | 18 / 5 | 7 / 6 | 10 / 5 |
| P to E | 20 / 7 | 8 / 7 | 16 / 7 |
| A to T | 20 / 6 | 16 / 7 | 12 / 6 |

Averaged over all 380 ordered pairs: BFS 11.0, DFS 11.0, Bi-directional 4.7. Bi-directional BFS never found a longer route than BFS; 2.4 checks that on every pair and stops if it ever does.

## How each program works

### 2.1 and 2.2

The same two loops as Lab 1, on an adjacency list instead of a grid. The queue or stack holds pairs of (intersection, route that reached it). A neighbour is marked visited when it is ADDED, not when it is taken out, so it can never be added twice.

### 2.3 Bi-directional BFS

Two searches, one from the source and one from the destination. Each keeps a parent dictionary, which is also its visited set. Each round the SMALLER frontier is expanded by one whole level, which keeps the two balanced. When a search reaches an intersection the other already has, they have met, and the route is the forward half up to the meeting point joined to the backward half after it.

Why it explores less: BFS from one end looks at everything within d roads of the source. Two searches look inside two areas of radius d/2, which is far less once the map branches.

Three details that are easy to get wrong:

- **Finish the level before stopping.** Several meeting points can appear in one level, and the shortest route goes through the best of them, not the first found. Stopping at the first can return a route one road too long.
- **The backward search uses the same adjacency list.** That is only right because every road goes both ways. On one way roads it would need the reversed graph.
- **Source equal to destination** returns the one intersection straight away, with nothing explored.

How "explored" is counted: an intersection counts when it is taken off a frontier and expanded, as in 2.1 and 2.2. The meeting point is found while expanding its neighbour and is never expanded itself, so Bi-directional BFS gets no credit for it.

### 2.4 Comparison

Runs the three searches on five trips and on every pair. The point of the table is that one trip proves little: DFS beats Bi-directional BFS on F to E (6 against 10), because the destination lies the way DFS goes first, and loses badly on A to T. Only BFS and Bi-directional BFS promise the fewest roads.

### 2.5 Visualisation

NetworkX draws the adjacency list as a graph, with the intersections at fixed positions so it looks like the map. Each search records the order it expanded the intersections in. The GIF colours one more per frame and numbers it with its turn. Blue is the forward search and purple the backward one, and the finished route is red.

## Complexity

For V intersections and E roads, with branching factor b and shortest route length d:

| | BFS | DFS | Bi-directional BFS |
|---|-----|-----|--------------------|
| Time | O(V + E) | O(V + E) | O(b^(d/2)) |
| Memory | O(V) | O(V) | O(b^(d/2)) |
| Fewest roads guaranteed | yes | no | yes |
