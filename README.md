<h1 align="center">ARTIFICIAL INTELLIGENCE</h1>
<p align="center">AI Laboratory, CS39002. Every lab, written twice: once properly, once short enough to copy into a record book.</p>

<p align="center">
  <img src="https://img.shields.io/github/last-commit/sbktckp/AI-Lab?style=flat-square" alt="last commit" />
  <img src="https://img.shields.io/badge/language-Python%203.12-blue?style=flat-square" alt="Python 3.12" />
  <img src="https://img.shields.io/badge/programs-21-brightgreen?style=flat-square" alt="programs" />
</p>

---

<h2 align="center">Live at <a href="https://smit.website/ai-lab">smit.website/ai-lab</a></h2>

<p align="center">
  <a href="https://smit.website/ai-lab/lab-1"><img src="https://smit.website/images/og/lab-1.png" alt="BFS and DFS on a football pitch, live at smit.website/ai-lab" width="720" /></a>
</p>

<p align="center">
  <a href="https://smit.website/ai-lab/lab-1"><b>Play against BFS</b></a> &nbsp;·&nbsp;
  <a href="https://smit.website/ai-lab/lab-1">Watch BFS and DFS search</a> &nbsp;·&nbsp;
  <a href="https://smit.website/ai-lab/lab-0">Lab 0 programs</a>
</p>

Everything in this repo is also on the website, in English, Hindi, Gujarati and Marathi. Nothing to install, and it works on a phone:

- every program, full and compact, with a copy button
- BFS and DFS passing a football around defenders, one step at a time, with the queue and stack on show
- a match where you try to score in as few moves as BFS, with levels and a new pitch every day

---

## START HERE

Open the repo in a GitHub Codespace: green **Code** button, then **Codespaces**, then **Create codespace on main**. The container installs Python 3.12, NumPy, Matplotlib, NetworkX and the Jupyter kernel before it hands you a terminal, and adds the Python and Jupyter extensions to the editor.

Then run a program whichever way suits you.

**Open a .py file and press the Run button**, the triangle at the top right of the editor. It runs that one file in a terminal panel, started from the file's own folder. Nothing to configure.

**Open the notebook** in a lab folder and press **Run All**. Pick the Python 3.12 kernel if it asks. The notebook is what gets submitted; the `.py` files are the same questions one file each, so a single answer can be run, shown or copied without scrolling.

**Or use the terminal:**

```bash
./run                  # list everything
./run 0.i              # valid neighbours of a maze cell, full version
./run compact/0.i      # the same thing, short enough to hand write
```

Words after the number go to the program:

```bash
./run 0.d 1 2 4 6      # Manhattan distance between (1, 2) and (4, 6)
./run 0.e -4 -9 -1     # max, min and average of your own list
```

## TWO VERSIONS OF EVERY PROGRAM

Each lab folder holds the full version, and a `compact/` folder beside it holds the short one.

**Full versions** are what the question deserves. Input is validated, edge cases are handled on purpose and explained in the docstring, and the searches print their stack or queue at every step so the algorithm can be watched rather than trusted. Read these to understand the idea.

**Compact versions** are the shortest code that still works and still prints what the sheet asks for. No validation, no tracing, a smaller example. Every compact file carries its sample input and its real output in the header, so the program and its sample run can be copied into the record book straight from the file. Each `compact/README.md` lists exactly what was given up, since that is what a TA tends to ask about.

The rule of thumb: learn from the full one, write the compact one, and be ready to say why they differ.

## THE LABS

| Lab | Topic | What it teaches | Live |
|-----|-------|-----------------|------|
| [0](Lab%200%20-%20Prerequisites%20and%20Python%20Setup) | Prerequisites and Python Setup | why DFS needs a stack and BFS a queue, mazes as 2D lists, valid moves, adjacency lists | [open](https://smit.website/ai-lab/lab-0) |
| [1](Lab%201%20-%20Uninformed%20Search%20%28BFS%20and%20DFS%29) | Uninformed Search | BFS for the shortest route through a maze, DFS for any route, and what each costs | [play](https://smit.website/ai-lab/lab-1) |
| [2](Lab%202%20-%20Route%20Finder%20%28Bidirectional%20BFS%29) | Route Finder | Bi-directional BFS on a city map, and how many intersections it saves against BFS and DFS, with a delivery game to play | [try it](https://smit.website/ai-lab/lab-2) |

The rest arrive as the semester goes, following the lab manual: UCS, best first and A*, the 8-puzzle, robot path planning, hill climbing, genetic algorithms, then minimax and alpha-beta.

## WHAT IS IN A LAB FOLDER

```
Lab 0 - Prerequisites and Python Setup/
  README.md                  the questions, how to run, how each program works
  24052326_Group 36.ipynb    the notebook that gets submitted
  0.0_setup_check.py         full version, docstring with the aim and the method
  0.a_student_details.py
  ...
  output/                    images the programs save, gitignored
  compact/
    README.md                what the short versions gave up
    0.0_setup_check.py       short version, with its input and output in the header
    ...
```

Program files are named by the label the lab sheet uses, then a short name, so `0.i_valid_neighbours.py` is question (i) of Lab 0. Nothing is renamed to be tidy, because matching the sheet matters more.

The notebook follows the name the sheet asked for. Lab 0 asked for `RollNo_Group X.ipynb`; the manual's general rule for the later labs is `RollNo_AssignmentNo.ipynb`, so Lab 1 is `24052326_1.ipynb`.

## HOW THE RUN BUTTON IS SET UP

The programs that draw something save the picture to `output/` by a relative path, so the folder a program is started FROM decides where its images land.

`.vscode/settings.json` turns on `python.terminal.executeInFileDir`, so the Run button always starts a program in its own folder, and sets the notebook root to the notebook's folder for the same reason. `.vscode/launch.json` does the same for the debugger, so breakpoints work too.

In a Codespace there is no screen, so plots are saved and not shown. Open the `.png` from the Explorer to see it. Run locally on Windows or macOS and a plot window opens as well.

## IF SOMETHING GOES WRONG

**`ModuleNotFoundError: No module named 'numpy'`** (or matplotlib, or networkx). The packages are installed for a different Python than the one running the file. Run `pip install -r requirements.txt` with the same interpreter, or `./run 0.0` to see which ones are missing.

**`./run` says permission denied.** The executable bit did not survive the clone. Run `chmod +x run` once, or call it as `bash run 0.i`.

**The notebook asks for a kernel and lists nothing.** The Jupyter extension needs `ipykernel`, which is in `requirements.txt`. Install it and reload the window.

**Your copy behaves differently from what a README describes.** Pull first, with `git stash` before it if you have local edits.

**Codespaces will not open.** Nothing here depends on it. Any machine with Python 3 works:

```bash
git clone https://github.com/sbktckp/AI-Lab.git
cd AI-Lab
pip install -r requirements.txt
./run 0.0
```

On Windows, run `./run` from Git Bash, or skip it and use `python "Lab 0 - Prerequisites and Python Setup/0.i_valid_neighbours.py"` from inside the folder.

Images and Python caches are gitignored, so running things never dirties the repo. `.gitattributes` pins line endings to LF, which is what keeps the `run` script working when the repo is cloned on Windows and opened in a Linux container.

## WHY IT IS PUBLIC

Mostly so I have one place to track my own work across the semester, and so it is easy to point someone at a specific solution when they ask. If you are taking a similar course and you found this, read the lab READMEs rather than only copying the code. The explanations are the part that survives the exam.

---

<p align="center">Smit, updated as the semester goes.</p>
