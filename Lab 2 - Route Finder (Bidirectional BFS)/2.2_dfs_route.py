"""
2.2 A route through a city with Depth-First Search

Aim: find one valid route between two intersections with DFS, and count the
intersections explored. The route is valid but not necessarily the shortest.

Method: the same loop as 2.1 with a stack in place of the queue. Take the
NEWEST entry, so one branch is followed as far as it goes before the search
returns to an older choice. Neighbours are pushed in reverse alphabetical
order so the alphabetically first one comes off the stack first. Change that
order and the route changes, though BFS would not change.

Usage: ./run 2.2                the default trip, A to T
       ./run 2.2 F E            source, then destination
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


def dfs(city, source, destination):
    """Return (route, intersections explored). The route is empty if there is none."""
    stack = [(source, [source])]
    visited = {source}
    explored = 0
    while stack:
        node, route = stack.pop()
        explored += 1
        if node == destination:
            return route, explored
        for neighbour in reversed(city[node]):
            if neighbour not in visited:
                visited.add(neighbour)
                stack.append((neighbour, route + [neighbour]))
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

    route, explored = dfs(CITY, source, destination)
    print(f"Source {source}   Destination {destination}\n")
    print(f"DFS route          : {' -> '.join(route) if route else 'none'}")
    print(f"DFS nodes explored : {explored}")
    print(f"DFS roads          : {len(route) - 1}" if route else "DFS: No route found")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
