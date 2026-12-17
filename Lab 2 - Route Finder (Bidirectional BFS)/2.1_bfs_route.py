"""
2.1 Shortest route through a city with Breadth-First Search

Aim: find the route with the fewest roads between two intersections of a city
map, using standard BFS, and count the intersections explored.

Method: the city is a graph. Each intersection is a node, each road an edge,
and the map is stored as an adjacency list, a dictionary from every
intersection to the intersections one road away. A queue holds (intersection,
route that reached it). Take the oldest entry, and if it is the destination,
stop. Otherwise add every neighbour not seen before to the back. First in,
first out means intersections are explored in order of distance from the
source, so the first route to reach the destination has the fewest roads.

The 20 intersections sit on a 5 by 4 block of the city: A to E along the top,
F to J, K to O, then P to T along the bottom. Neighbours are tried in
alphabetical order, so the same input always gives the same output.

Usage: ./run 2.1                the default trip, A to T
       ./run 2.1 F E            source, then destination
"""
import sys
from collections import deque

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
        neighbours.sort()  # alphabetical, so the output never changes
    return city


CITY = build_map(ROADS)


def bfs(city, source, destination):
    """Return (route, intersections explored). The route is empty if there is none."""
    queue = deque([(source, [source])])
    visited = {source}
    explored = 0
    while queue:
        node, route = queue.popleft()
        explored += 1
        if node == destination:
            return route, explored
        for neighbour in city[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append((neighbour, route + [neighbour]))
    return [], explored


def read_trip(argv):
    """Source and destination from the command line, or the defaults."""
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

    route, explored = bfs(CITY, source, destination)
    print(f"Source {source}   Destination {destination}\n")
    print(f"BFS route          : {' -> '.join(route) if route else 'none'}")
    print(f"BFS nodes explored : {explored}")
    print(f"BFS roads          : {len(route) - 1}" if route else "BFS: No route found")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
