"""
Lab 0, Q0.b  Positive, negative or zero

Idea: Compare the number with zero. Two comparisons, and whatever is left is zero.

Input
  Enter a number: -7

Output
  Negative
"""
n = float(input("Enter a number: "))
if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")
