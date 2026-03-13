# AI Maze Solver

A Python program that generates a maze and finds a path from start to goal using **BFS**, **DFS**, or **A\***. The maze and the algorithm’s explored cells are visualized with matplotlib.

## Quick start

**1. Open a terminal and go into the project folder:**

```bash
cd /Users/adithibadrinarayanan/Desktop/projects/ai_maze_solver
```

**2. Install dependencies (one time):**

Try these in order until one works:

```bash
python3 -m pip install matplotlib
```

If that fails, try:

```bash
pip3 install matplotlib
```

If both fail, you may need to install Python/pip first (e.g. from [python.org](https://www.python.org/downloads/) or with Homebrew: `brew install python`).

**3. Run the program:**

```bash
python3 maze_solver.py
```

You must run `python3 maze_solver.py` from inside the `ai_maze_solver` folder, otherwise you’ll get “No such file or directory” because Python looks for `maze_solver.py` in your current directory.

**Alternative:** run from anywhere using the full path to the script:

```bash
python3 /Users/adithibadrinarayanan/Desktop/projects/ai_maze_solver/maze_solver.py
```
(Install matplotlib first with one of the commands above.)

- **Maze size**: e.g. `15` for a 15×15 grid (will be adjusted to odd dimensions for proper walls).
- **Algorithm**: `bfs`, `dfs`, or `astar`.

The program will generate a maze, run the chosen algorithm, and open a window showing the maze with visited cells and the solution path.

## Algorithms

### Breadth First Search (BFS)

- **Data structure**: Queue (FIFO).
- **Behavior**: Expands all cells at the current “distance” from the start before going deeper. Explores in layers.
- **Result**: Guarantees a **shortest path** (in number of steps) when all steps have the same cost.
- **Use case**: When you need the shortest path and the maze is unweighted.

### Depth First Search (DFS)

- **Data structure**: Stack (LIFO).
- **Behavior**: Goes as deep as possible along one branch before backtracking. Does not expand by distance.
- **Result**: Finds *some* path from start to goal, but **not** necessarily the shortest.
- **Use case**: When any path is enough or when exploring structure (e.g. maze generation).

### A\*

- **Data structure**: Priority queue (min-heap), ordered by \(f = g + h\):
  - \(g\) = cost from start to current cell (here: number of steps).
  - \(h\) = heuristic estimate from current cell to goal (here: Manhattan distance).
- **Behavior**: Prefers cells that look closer to the goal. Expands fewer nodes than BFS when a good path exists.
- **Result**: Guarantees a **shortest path** as long as the heuristic is **admissible** (never overestimates). Manhattan distance is admissible for 4-directional movement.
- **Use case**: Faster than BFS on large grids when you still want a shortest path.

## What you see in the plot

- **Black**: Walls.
- **White**: Empty path (unvisited).
- **Green**: Start.
- **Red**: Goal.
- **Light blue**: Cells explored by the algorithm (visited).
- **Yellow**: The solution path from start to goal.

The window title shows the algorithm name, number of nodes explored, and (if a path was found) the path length.

## Project structure

- `maze_solver.py` – Maze generation (recursive backtracking), BFS/DFS/A\* implementations, and matplotlib visualization.
- `requirements.txt` – Python dependency: `matplotlib`.
- `README.md` – This file.

## Requirements

- Python 3.7+
- matplotlib
