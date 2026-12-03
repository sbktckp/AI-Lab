"""
0.e Maximum, minimum and average of a list without NumPy

Aim: find the largest value, the smallest value and the mean of a list using
plain Python only.

Method: one pass. Seed the maximum and minimum with the first element, then
compare every element against both and keep a running total. The average is
the total divided by the count. That is O(n) time and O(1) extra space.

The built-ins max(), min() and sum() would also avoid NumPy, but they walk the
list three times and hide the comparison the question is asking for.

Seeding with the first element, rather than with 0, is the part to get right:
a seed of 0 would report a maximum of 0 for a list of negative numbers.

Usage: with no arguments it uses a sample list. Numbers on the command line
replace it, for example:  ./run 0.e -4 -9 -1
"""
import sys


def list_stats(values):
    if not values:
        raise ValueError("the list is empty")
    largest = smallest = values[0]
    total = 0
    for v in values:
        if v > largest:
            largest = v
        if v < smallest:
            smallest = v
        total += v
    return largest, smallest, total / len(values)


SAMPLE = [12, 45, 7, 23, 56, 89, 3, 34]


def main(argv):
    if argv:
        try:
            data = [float(x) if "." in x else int(x) for x in argv]
        except ValueError:
            print("Every argument must be a number")
            return 1
    else:
        data = SAMPLE

    largest, smallest, average = list_stats(data)
    print(f"List    : {data}")
    print(f"Maximum : {largest}")
    print(f"Minimum : {smallest}")
    print(f"Average : {average:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
