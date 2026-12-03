"""
Lab 0, Q0.e  Maximum, minimum and average without NumPy

Idea: Seed max and min with the first element, then one loop updates both and a running sum.

Output
  Max: 89 Min: 3 Avg: 33.62
"""
a = [12, 45, 7, 23, 56, 89, 3, 34]
mx = mn = a[0]
s = 0
for x in a:
    if x > mx: mx = x
    if x < mn: mn = x
    s += x
print("Max:", mx, "Min:", mn, "Avg:", round(s / len(a), 2))
