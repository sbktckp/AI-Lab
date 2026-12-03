"""
0.b Positive, negative or zero

Aim: read a number from the keyboard and say whether it is positive,
negative or zero.

Method: parse the text with float(), so both 7 and -2.5 are accepted, then
compare against zero. Two edge cases are handled on purpose:
  - text that is not a number is rejected with a message, not a traceback
  - "nan" parses as a float but is neither greater than, less than nor equal
    to zero, so without a check it would fall through to the last branch and
    be reported as zero
-0 compares equal to 0, so it is correctly reported as zero.
"""
import math
import sys


def classify(x):
    if math.isnan(x):
        return "not a number"
    if x > 0:
        return "positive"
    if x < 0:
        return "negative"
    return "zero"


def main():
    text = input("Enter a number: ").strip()
    try:
        x = float(text)
    except ValueError:
        print(f"'{text}' is not a number")
        return 1

    result = classify(x)
    if result == "zero":
        print("The number is zero")
    else:
        print(f"{text} is {result}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
