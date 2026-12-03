"""
0.d Manhattan distance between two grid cells

Aim: write a function that returns the Manhattan distance between two cells
(r1, c1) and (r2, c2) of a grid.

Method: d = |r1 - r2| + |c1 - c2|. It is the number of single steps up, down,
left or right needed to get from one cell to the other on an empty grid, which
is why it reappears in later labs as the heuristic for grid search and for the
8-puzzle.

Usage: with no arguments it runs a few sample pairs. Four numbers on the
command line pick a pair, for example:  ./run 0.d 1 2 4 6
"""
import sys


def manhattan_distance(cell1, cell2):
    (r1, c1), (r2, c2) = cell1, cell2
    return abs(r1 - r2) + abs(c1 - c2)


SAMPLES = [((1, 2), (4, 6)), ((0, 0), (0, 0)), ((3, 5), (0, 1)), ((2, 2), (2, 7))]


def main(argv):
    if argv:
        if len(argv) != 4:
            print("Give four whole numbers: r1 c1 r2 c2")
            return 1
        try:
            r1, c1, r2, c2 = map(int, argv)
        except ValueError:
            print("Give four whole numbers: r1 c1 r2 c2")
            return 1
        pairs = [((r1, c1), (r2, c2))]
    else:
        pairs = SAMPLES

    for a, b in pairs:
        print(f"Manhattan distance between {a} and {b} = {manhattan_distance(a, b)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
