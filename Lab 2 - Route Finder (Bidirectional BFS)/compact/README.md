# Compact versions, Lab 2

Shortest code that works, for copying into the lab record by hand. Each file carries its real output in the header.

```bash
./run compact/2.1
./run compact/2.2
./run compact/2.3
./run compact/2.4
./run compact/2.5
```

## What was traded away

- the map is written out as a dictionary of lists, not built from a list of roads, so there is no `build_map` and a new road has to be added in both places
- no choosing the source and destination from the command line, and no check that they are on the map
- the trip is fixed at A to T, and source equal to destination is not handled
- 2.4 prints (explored, roads) for one trip, not the table of five trips, the all pairs average or the bar chart
- 2.4 gets the bidirectional road count from the parent chains instead of building the route
- 2.5 draws one route with NetworkX's own `shortest_path`, not three searches side by side, and saves no animation. It may pick a different 6 road route from 2.1, since several tie
- the full 2.5 (three panels, the order each intersection was explored in, a GIF) has no compact version of the animation

If the question asks for the route itself from bidirectional BFS, write the full version's `chain` and the join of the two halves.
