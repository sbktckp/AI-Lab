"""
Lab 0, Q0.h  Binary maze as a 2D list

Idea: A list of lists, 1 for open and 0 for a wall. len(maze) is the rows, len(maze[0]) the columns.

Output
  [1, 0, 1, 1]
  [1, 1, 1, 0]
  [0, 1, 0, 1]
  [1, 1, 1, 1]
  Rows: 4 Columns: 4
"""
maze = [[1, 0, 1, 1],
        [1, 1, 1, 0],
        [0, 1, 0, 1],
        [1, 1, 1, 1]]
for row in maze:
    print(row)
print("Rows:", len(maze), "Columns:", len(maze[0]))
