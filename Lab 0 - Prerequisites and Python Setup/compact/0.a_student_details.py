"""
Lab 0, Q0.a  Name, roll number, section and Python version

Idea: sys.version holds the running interpreter's version; the first word is the number.

Output
  Name        : Smit Bharat Patil
  Roll number : 24052326
  Section     : CSE-36
  Python      : 3.12.10
"""
import sys
print("Name        :", "Smit Bharat Patil")
print("Roll number :", "24052326")
print("Section     :", "CSE-36")
print("Python      :", sys.version.split()[0])
