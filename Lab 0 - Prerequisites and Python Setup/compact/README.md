# Compact versions, Lab 0

Shortest code that works, for copying into the lab record by hand. Each file carries its own input and output in the header, so you can write the program and the sample run straight out of it.

Run them from the repo root:

```bash
./run compact/0.0
./run compact/0.b
./run compact/0.i
```

Or from in here:

```bash
python 0.i_valid_neighbours.py
```

## What was traded away

These are shorter because they give things up, and knowing which things is usually the viva question:

- 0.0 is the sheet's own four lines, so a missing library stops at the first failed import with a traceback, instead of naming every missing one
- 0.b does not catch text that is not a number, so `abc` crashes with a `ValueError`, and `nan` is wrongly reported as zero, since every comparison with it is false
- 0.c does not reject a negative n; it just prints nothing
- 0.d and 0.e use one fixed example instead of taking values from the command line, and 0.e assumes the list is not empty
- 0.f and 0.g show push and pop with a bare list and deque, without the underflow check or the DFS and BFS trace; the reason each search uses that structure is a two line comment
- 0.h uses a smaller 4 x 4 maze, prints the rows but not each column, and draws no picture
- 0.i returns the valid neighbours without saying why the others were rejected
- 0.j prints the lists as Python lists, does not check that each edge is listed under both ends, and draws no picture

Use the full versions when you want to understand the question. Use these when you need to fill pages of a lab record.
