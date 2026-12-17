"""
2.4 Compare Bidirectional BFS with standard BFS and DFS

Aim: run all three searches on the same map and compare the intersections each
explores and the length of the route each finds.

Method: the three searches from 2.1, 2.2 and 2.3, run on a table of trips and
then on every possible trip. One trip proves little, so the table has a short
trip, a long one and the corner to corner worst case, and the all pairs line
averages over all 380 ordered pairs of the 20 intersections.

What to look for:
  * Bidirectional BFS always finds a route as short as BFS (the check below
    would stop the program if it did not), and explores fewer intersections.
  * DFS can explore fewer than either, when the destination lies the way it
    goes first, but its route can be longer. It promises nothing about length.

A bar chart of the default trip is saved to output/2.4_comparison.png.
"""
import os
from collections import deque

import matplotlib

if os.name != "nt" and not os.environ.get("DISPLAY"):
    matplotlib.use("Agg")  # no screen, as in a Codespace: save the image only
import matplotlib.pyplot as plt

ROADS = """
A-B B-C C-D D-E   F-G H-I I-J   K-L L-M M-N N-O   P-Q Q-R R-S S-T
A-F B-G C-H D-I E-J   F-K G-L H-M I-N J-O   K-P L-Q M-R N-S O-T
H-N G-M
"""


def build_map(roads):
    city = {}
    for road in roads.split():
        a, b = road.split("-")
        city.setdefault(a, []).append(b)
        city.setdefault(b, []).append(a)
    for neighbours in city.values():
        neighbours.sort()
    return city


CITY = build_map(ROADS)


def search(city, source, destination, method):
    """method is "bfs" or "dfs". Return (route, intersections explored)."""
    frontier = deque([(source, [source])])
    visited = {source}
    explored = 0
    for_dfs = method == "dfs"
    while frontier:
        node, route = frontier.pop() if for_dfs else frontier.popleft()
        explored += 1
        if node == destination:
            return route, explored
        for neighbour in reversed(city[node]) if for_dfs else city[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                frontier.append((neighbour, route + [neighbour]))
    return [], explored


def chain(parents, node):
    steps = []
    while node is not None:
        steps.append(node)
        node = parents[node]
    return steps


def bidirectional(city, source, destination):
    if source == destination:
        return [source], 0
    forward, backward = {source: None}, {destination: None}
    forward_frontier, backward_frontier = [source], [destination]
    explored = 0
    while forward_frontier and backward_frontier:
        go_forward = len(forward_frontier) <= len(backward_frontier)
        frontier, own, other = (
            (forward_frontier, forward, backward) if go_forward else (backward_frontier, backward, forward)
        )
        next_frontier, meetings = [], []
        for node in frontier:
            explored += 1
            for neighbour in city[node]:
                if neighbour not in own:
                    own[neighbour] = node
                    next_frontier.append(neighbour)
                    if neighbour in other:
                        meetings.append(neighbour)
        if go_forward:
            forward_frontier = next_frontier
        else:
            backward_frontier = next_frontier
        if meetings:
            routes = [chain(forward, m)[::-1] + chain(backward, m)[1:] for m in meetings]
            return min(routes, key=len), explored
    return [], explored


def run_all(source, destination):
    """(route, explored) for BFS, DFS and bidirectional BFS."""
    return (
        search(CITY, source, destination, "bfs"),
        search(CITY, source, destination, "dfs"),
        bidirectional(CITY, source, destination),
    )


def main():
    trips = [("A", "B"), ("F", "E"), ("A", "O"), ("P", "E"), ("A", "T")]
    print("  trip   | BFS explored/roads | DFS explored/roads | Bi explored/roads")
    print("  -------+--------------------+--------------------+------------------")
    for source, destination in trips:
        (b, bn), (d, dn), (i, inn) = run_all(source, destination)
        assert len(i) == len(b), "bidirectional BFS must be as short as BFS"
        cells = [f"{n} / {len(r) - 1}" for r, n in ((b, bn), (d, dn), (i, inn))]
        print(f"  {source} to {destination} | {cells[0]:<18} | {cells[1]:<18} | {cells[2]}")

    totals = {"BFS": 0, "DFS": 0, "Bi": 0}
    pairs = 0
    for source in CITY:
        for destination in CITY:
            if source != destination:
                (b, bn), (d, dn), (i, inn) = run_all(source, destination)
                assert len(i) == len(b)
                totals["BFS"] += bn
                totals["DFS"] += dn
                totals["Bi"] += inn
                pairs += 1
    print(f"\n  average explored over all {pairs} trips:  "
          + "   ".join(f"{name} {total / pairs:.1f}" for name, total in totals.items()))

    (b, bn), (d, dn), (i, inn) = run_all("A", "T")
    os.makedirs("output", exist_ok=True)
    figure, axes = plt.subplots(1, 2, figsize=(8, 3.5))
    names = ["BFS", "DFS", "Bidirectional"]
    colours = ["steelblue", "darkorange", "seagreen"]
    for axis, title, values in (
        (axes[0], "Intersections explored", [bn, dn, inn]),
        (axes[1], "Roads in route", [len(b) - 1, len(d) - 1, len(i) - 1]),
    ):
        axis.bar_label(axis.bar(names, values, color=colours))
        axis.set_title(title)
    figure.suptitle("Trip A to T")
    figure.tight_layout()
    figure.savefig("output/2.4_comparison.png")
    print("\nChart saved to output/2.4_comparison.png")
    if matplotlib.get_backend().lower() != "agg":
        plt.show()


if __name__ == "__main__":
    main()
