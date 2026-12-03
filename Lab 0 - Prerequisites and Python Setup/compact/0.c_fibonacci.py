"""
Lab 0, Q0.c  First n Fibonacci numbers

Idea: Keep only the last two terms and slide them forward: (a, b) -> (b, a + b).

Input
  Enter n: 10

Output
  0 1 1 2 3 5 8 13 21 34
"""
n = int(input("Enter n: "))
a, b = 0, 1
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()
