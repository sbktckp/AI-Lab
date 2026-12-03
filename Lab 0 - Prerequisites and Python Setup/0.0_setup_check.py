"""
0.0 Software setup check

Aim: confirm that NumPy, Matplotlib and NetworkX are installed and can be
imported by the interpreter that runs this file.

Method: import each library by name and print its version. A missing library
is reported by name along with the pip command that installs it, instead of a
bare ImportError traceback.
"""
import importlib
import sys

REQUIRED = ("numpy", "matplotlib", "networkx")


def main():
    missing = []
    print(f"Python {sys.version.split()[0]}\n")
    for name in REQUIRED:
        try:
            module = importlib.import_module(name)
        except ImportError:
            missing.append(name)
            print(f"  {name:<11} MISSING")
        else:
            print(f"  {name:<11} {module.__version__}")

    if missing:
        print("\nInstall them with:  pip install " + " ".join(missing))
        return 1

    print("\nAI Laboratory setup is complete.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
