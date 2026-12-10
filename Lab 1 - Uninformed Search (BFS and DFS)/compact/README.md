# Compact versions, Lab 1

Shortest code that works, for copying into the lab record by hand. Each file carries its real output in the header.

```bash
./run compact/1.1
./run compact/1.2
./run compact/1.3
./run compact/1.4
```

## What was traded away

- there is no `is_valid` function in 1.1 and 1.2; the check is one line inside the loop, with the size 5 written in, so a different sized maze needs that line changed
- no choosing the start and goal from the command line, and no check that they are open cells
- the maze is not drawn and no chart is saved
- 1.3 and 1.4 print (moves, explored) pairs and not the paths or a formatted table
- 1.1 and 1.2 keep only the path in the container, and read the current cell as `path[-1]`

If the question asks for a function that checks a cell, write the full version's `is_valid`.
