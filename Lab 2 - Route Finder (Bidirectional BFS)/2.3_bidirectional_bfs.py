"""
2.3 Bidirectional BFS

Aim: find the shortest route between two intersections while exploring fewer
intersections than standard BFS.

Method: run two BFS searches at once, one forward from the source and one
backward from the destination. Each remembers, for every intersection it has
reached, the one it came from (a parent dictionary, which also doubles as its
visited set). Each round, the smaller frontier is expanded by one whole level.
The moment a search reaches an intersection the other has already reached, the
two have met. The route is the forward half up to the meeting point joined to
the backward half after it.

Why it explores less: BFS from one end looks at every intersection within d
roads of the source, a circle of radius d. Two searches look inside two circles
of radius d/2. On a map where the number of intersections grows with the
square of the radius, that is about half the area, and on a graph with more
branching it is far less.

Three details that make it correct:
  * A level is finished before the search stops. Several meeting points can
    appear in one level, and the shortest route goes through the best one, not
    the first one found.
  * Roads go both ways, so the backward search uses the same adjacency list.
  * Source equal to destination is answered at once with a route of one
    intersection and nothing explored.

"Explored" counts intersections taken off a frontier and expanded, which is
how 2.1 and 2.2 count too. The meeting point is found while expanding its
neighbour and is never expanded itself.

Usage: ./run 2.3                the default trip, A to T
       ./run 2.3 F E            source, then destination
"""
import sys

ROADS = """
A-B B-C C-D D-E   F-G H-I I-J   K-L L-M M-N N-O   P-Q Q-R R-S S-T
A-F B-G C-H D-I E-J   F-K G-L H-M I-N J-O   K-P L-Q M-R N-S O-T
H-N G-M
"""
SOURCE = "A"
DESTINATION = "T"


def build_map(roads):
    """Adjacency list from text like "A-B B-C". A road goes both ways."""
    city = {}
    for road in roads.split():
        a, b = road.split("-")
        city.setdefault(a, []).append(b)
        city.setdefault(b, []).append(a)
    for neighbours in city.values():
        neighbours.sort()
    return city


CITY = build_map(ROADS)


def chain(parents, node):
    """Follow parents from node back to where that search began."""
    steps = []
    while node is not None:
        steps.append(node)
        node = parents[node]
    return steps


def bidirectional_bfs(city, source, destination):
    """Return (route, intersections explored). The route is empty if there is none."""
    if source == destination:
        return [source], 0

    forward = {source: None}       # intersection -> where the forward search came from
    backward = {destination: None}
    forward_frontier = [source]
    backward_frontier = [destination]
    explored = 0

    while forward_frontier and backward_frontier:
        # Expand the smaller side. It keeps the two searches balanced.
        go_forward = len(forward_frontier) <= len(backward_frontier)
        frontier, own, other = (
            (forward_frontier, forward, backward)
            if go_forward
            else (backward_frontier, backward, forward)
        )

        next_frontier = []
        meetings = []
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
            routes = []
            for meeting in meetings:
                first_half = chain(forward, meeting)[::-1]    # source ... meeting
                second_half = chain(backward, meeting)[1:]    # after meeting ... destination
                routes.append(first_half + second_half)
            return min(routes, key=len), explored
    return [], explored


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

    route, explored = bidirectional_bfs(CITY, source, destination)
    print(f"Source {source}   Destination {destination}\n")
    print(f"Bidirectional route          : {' -> '.join(route) if route else 'none'}")
    print(f"Bidirectional nodes explored : {explored}")
    print(f"Bidirectional roads          : {len(route) - 1}" if route else "Bidirectional: No route found")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
