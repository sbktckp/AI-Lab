"""
0.a Print name, roll number, section and Python version

Aim: print the student's details and the version of the Python interpreter
that is running the program.

Method: the details are constants at the top of the file. The version comes
from sys.version_info at run time, so it reports whichever interpreter
actually ran the file. That matters on a machine with more than one Python
installed, which is exactly when this check is useful.
"""
import platform
import sys

NAME = "Smit Bharat Patil"
ROLL_NO = "24052326"
SECTION = "CSE-36"


def main():
    v = sys.version_info
    print(f"Name           : {NAME}")
    print(f"Roll number    : {ROLL_NO}")
    print(f"Section        : {SECTION}")
    print(f"Python version : {v.major}.{v.minor}.{v.micro}")
    print(f"Implementation : {platform.python_implementation()} on {platform.system()}")


if __name__ == "__main__":
    main()
