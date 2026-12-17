"""
2.5 Visualise the search with NetworkX

Aim: draw the city map as a graph and show, for BFS, DFS and bidirectional BFS
side by side, which intersections each explored, in what order, and the route
each one ended with.

Method: each search from 2.1 to 2.3 is repeated here with one addition, it
records every intersection as it is expanded. NetworkX turns the adjacency
list into a graph and draws it; the intersections sit at fixed positions so
the picture looks like the map. Each frame of the animation colours one more
intersection in all three panels and numbers it with its turn. When a search
finishes, its route is drawn in red on top.

Colours: blue is explored. For bidirectional BFS, blue is the forward search
from the source and purple is the backward search from the destination.

Saves output/2.5_search.gif (the animation) and output/2.5_search.png (the
last frame). Neither needs a screen, so both work in a Codespace.

Usage: ./run 2.5                the default trip, A to T
       ./run 2.5 F E            source, then destination
"""
import os
import sys
from collections import deque

import matplotlib

if os.name != "nt" and not os.environ.get("DISPLAY"):
    matplotlib.use("Agg")  # no screen, as in a Codespace: save the files only
import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.animation import FuncAnimation, PillowWriter

ROADS = """
A-B B-C C-D D-E   F-G H-I I-J   K-L L-M M-N N-O   P-Q Q-R R-S S-T
A-F B-G C-H D-I E-J   F-K G-L H-M I-N J-O   K-P L-Q M-R N-S O-T
H-N G-M
"""
SOURCE = "A"
DESTINATION = "T"

# Where each intersection is drawn. Row 3 is the top of the map.
POSITIONS = {
    name: (column, 3 - row)
    for row, names in enumerate(["ABCDE", "FGHIJ", "KLMNO", "PQRST"])
    for column, name in enumerate(names)
}

COLOURS = {"open": "#ffffff", "forward": "#a9d6f5", "backward": "#d0bfff", "source": "#69db7c",
           "destination": "#ffd43b", "route": "#e03131"}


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


def search(source, destination, method):
    """BFS or DFS. Return (route, expansions) with expansions = [(node, side)]."""
    frontier = deque([(source, [source])])
    visited = {source}
    order = []
    for_dfs = method == "dfs"
    while frontier:
        node, route = frontier.pop() if for_dfs else frontier.popleft()
        order.append((node, "forward"))
        if node == destination:
            return route, order
        for neighbour in reversed(CITY[node]) if for_dfs else CITY[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                frontier.append((neighbour, route + [neighbour]))
    return [], order


def chain(parents, node):
    steps = []
    while node is not None:
        steps.append(node)
        node = parents[node]
    return steps


def bidirectional(source, destination):
    if source == destination:
        return [source], []
    forward, backward = {source: None}, {destination: None}
    forward_frontier, backward_frontier = [source], [destination]
    order = []
    while forward_frontier and backward_frontier:
        go_forward = len(forward_frontier) <= len(backward_frontier)
        frontier, own, other = (
            (forward_frontier, forward, backward) if go_forward else (backward_frontier, backward, forward)
        )
        next_frontier, meetings = [], []
        for node in frontier:
            order.append((node, "forward" if go_forward else "backward"))
            for neighbour in CITY[node]:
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
            return min(routes, key=len), order
    return [], order


def draw_panel(axis, graph, title, route, order, shown, source, destination):
    """Draw one panel with the first `shown` expansions coloured in."""
    axis.clear()
    colour = {name: COLOURS["open"] for name in graph}
    turn = {}
    for count, (node, side) in enumerate(order[:shown], start=1):
        colour[node] = COLOURS[side]
        turn.setdefault(node, count)
    done = shown >= len(order)
    on_route = set(route) if done else set()
    route_edges = list(zip(route, route[1:])) if done else []

    nx.draw_networkx_edges(graph, POSITIONS, ax=axis, edge_color="#adb5bd", width=1.5)
    if route_edges:
        nx.draw_networkx_edges(graph, POSITIONS, ax=axis, edgelist=route_edges, edge_color=COLOURS["route"], width=4)
    nx.draw_networkx_nodes(
        graph, POSITIONS, ax=axis, node_size=520, node_color=[colour[n] for n in graph],
        edgecolors=[COLOURS["route"] if n in on_route else "#343a40" for n in graph],
        linewidths=[3 if n in on_route else 1 for n in graph],
    )
    labels = {n: (f"{n}\n{turn[n]}" if n in turn else n) for n in graph}
    nx.draw_networkx_labels(graph, POSITIONS, labels=labels, ax=axis, font_size=7)
    # Ring the two ends so they stay visible whatever colour they are explored in.
    for node, key in ((source, "source"), (destination, "destination")):
        x, y = POSITIONS[node]
        axis.plot(x, y, "o", markersize=26, markerfacecolor="none", markeredgecolor=COLOURS[key], markeredgewidth=3)
    explored = min(shown, len(order))
    note = f"{explored} explored" + (f", {len(route) - 1} roads" if done and route else "")
    axis.set_title(f"{title}\n{note}", fontsize=10)
    axis.set_axis_off()
    axis.set_xlim(-0.5, 4.5)
    axis.set_ylim(-0.5, 3.5)


def read_trip(argv):
    if not argv:
        return SOURCE, DESTINATION
    if len(argv) != 2:
        raise ValueError("give two intersections: source destination")
    source, destination = (name.upper() for name in argv)
    for name in (source, destination):
        if name not in CITY:
            raise ValueError(f"{name} is not on the map (use A to T)")
    return source, destination


def main(argv):
    try:
        source, destination = read_trip(argv)
    except ValueError as error:
        print(error)
        return 1

    graph = nx.Graph(CITY)
    runs = [
        ("BFS", *search(source, destination, "bfs")),
        ("DFS", *search(source, destination, "dfs")),
        ("Bidirectional BFS", *bidirectional(source, destination)),
    ]
    longest = max(len(order) for _, _, order in runs)

    figure, axes = plt.subplots(1, 3, figsize=(13, 4.6))
    figure.suptitle(f"Route from {source} to {destination}", y=0.99)
    figure.subplots_adjust(top=0.78, left=0.02, right=0.98)

    def frame(step):
        for axis, (title, route, order) in zip(axes, runs):
            draw_panel(axis, graph, title, route, order, step, source, destination)

    os.makedirs("output", exist_ok=True)
    frame(longest + 1)
    figure.savefig("output/2.5_search.png", dpi=110)

    # A few extra frames at the end hold the finished picture on screen.
    animation = FuncAnimation(figure, frame, frames=range(0, longest + 4), interval=600)
    animation.save("output/2.5_search.gif", writer=PillowWriter(fps=2))
    print("Saved output/2.5_search.png and output/2.5_search.gif")
    for title, route, order in runs:
        print(f"  {title:<18} {len(order):>2} explored   route {' -> '.join(route) if route else 'none'}")
    if matplotlib.get_backend().lower() != "agg":
        plt.show()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
