"""
0.c First n Fibonacci numbers

Aim: read n and print the first n terms of the Fibonacci sequence
0, 1, 1, 2, 3, 5, 8, ...

Method: a generator that keeps only the last two terms. Each step yields the
current term and slides the pair forward, (a, b) -> (b, a + b). That is O(n)
time and O(1) extra space, against the O(2^n) of the textbook recursive
definition, which recomputes the same terms over and over.

Python integers never overflow, so n = 100 prints exact values where a C int
would have wrapped around near term 47.
"""
import sys


def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


def main():
    text = input("Enter n: ").strip()
    try:
        n = int(text)
    except ValueError:
        print(f"'{text}' is not a whole number")
        return 1
    if n < 0:
        print("n cannot be negative")
        return 1

    terms = list(fibonacci(n))
    print(f"First {n} Fibonacci numbers:")
    print(" ".join(str(t) for t in terms) if terms else "(none)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
