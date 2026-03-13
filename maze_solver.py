"""
AI Maze Solver – generate a maze and find the path using BFS, DFS, or A*.

Run:
    cd /Users/adithibadrinarayanan/Desktop/projects/ai_maze_solver
    pip install -r requirements.txt
    python3 maze_solver.py

You will be prompted for maze size (e.g. 15) and algorithm (bfs, dfs, astar).
The program generates a maze, runs the chosen algorithm, and shows the
explored cells and the solution path in a matplotlib window.
"""

import heapq
import random
from collections import deque
from typing import List, Tuple, Optional, Set

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# Cell types
WALL = 1
PATH = 0
START = 2
GOAL = 3

# For visualization / interactive play
VISITED = 4
SOLUTION = 5
PLAYER = 6  # for interactive play mode

# 4 directions: up, down, left, right
DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def generate_maze(rows: int, cols: int) -> List[List[int]]:
    """
    Generate a perfect maze using recursive backtracking.
    Returns a 2D grid where 0 = path, 1 = wall.
    Uses odd dimensions internally so we have a grid of "cells" with walls between.
    """
    # Ensure odd dimensions for proper walls
    if rows % 2 == 0:
        rows += 1
    if cols % 2 == 0:
        cols += 1
    grid = [[WALL] * cols for _ in range(rows)]

    def carve(r: int, c: int) -> None:
        grid[r][c] = PATH
        for dr, dc in random.sample(DIRS, 4):
            nr, nc = r + 2 * dr, c + 2 * dc
            if 1 <= nr < rows - 1 and 1 <= nc < cols - 1 and grid[nr][nc] == WALL:
                grid[r + dr][c + dc] = PATH
                carve(nr, nc)

    carve(1, 1)
    return grid


def set_start_goal(grid: List[List[int]]) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    """Set start at top-left area and goal at bottom-right; return (start, goal)."""
    rows, cols = len(grid), len(grid[0])
    start = (1, 1)
    goal = (rows - 2, cols - 2)
    grid[start[0]][start[1]] = START
    grid[goal[0]][goal[1]] = GOAL
    return start, goal


def get_neighbors(grid: List[List[int]], r: int, c: int) -> List[Tuple[int, int]]:
    """Return list of (row, col) that are walkable (path/start/goal)."""
    rows, cols = len(grid), len(grid[0])
    out = []
    for dr, dc in DIRS:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            cell = grid[nr][nc]
            if cell in (PATH, START, GOAL):
                out.append((nr, nc))
    return out


def bfs(
    grid: List[List[int]],
    start: Tuple[int, int],
    goal: Tuple[int, int],
) -> Tuple[Optional[List[Tuple[int, int]]], Set[Tuple[int, int]]]:
    """BFS: queue. Returns (path from start to goal or None, set of visited cells)."""
    queue = deque([start])
    visited: Set[Tuple[int, int]] = {start}
    parent: dict = {start: None}

    while queue:
        r, c = queue.popleft()
        if (r, c) == goal:
            path = []
            node = (r, c)
            while node is not None:
                path.append(node)
                node = parent[node]
            path.reverse()
            return path, visited

        for nr, nc in get_neighbors(grid, r, c):
            if (nr, nc) not in visited:
                visited.add((nr, nc))
                parent[(nr, nc)] = (r, c)
                queue.append((nr, nc))

    return None, visited


def dfs(
    grid: List[List[int]],
    start: Tuple[int, int],
    goal: Tuple[int, int],
) -> Tuple[Optional[List[Tuple[int, int]]], Set[Tuple[int, int]]]:
    """DFS: stack. Returns (path from start to goal or None, set of visited cells)."""
    stack = [start]
    visited: Set[Tuple[int, int]] = {start}
    parent: dict = {start: None}

    while stack:
        r, c = stack.pop()
        if (r, c) == goal:
            path = []
            node = (r, c)
            while node is not None:
                path.append(node)
                node = parent[node]
            path.reverse()
            return path, visited

        for nr, nc in get_neighbors(grid, r, c):
            if (nr, nc) not in visited:
                visited.add((nr, nc))
                parent[(nr, nc)] = (r, c)
                stack.append((nr, nc))

    return None, visited


def manhattan(a: Tuple[int, int], b: Tuple[int, int]) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(
    grid: List[List[int]],
    start: Tuple[int, int],
    goal: Tuple[int, int],
) -> Tuple[Optional[List[Tuple[int, int]]], Set[Tuple[int, int]]]:
    """A*: priority queue with f = g + h. Returns (path or None, set of visited cells)."""
    # (f, counter, node) to break ties
    counter = 0
    h0 = manhattan(start, goal)
    heap: List[Tuple[int, int, int, Tuple[int, int]]] = [(h0, counter, 0, start)]
    visited: Set[Tuple[int, int]] = set()
    g_score: dict = {start: 0}
    parent: dict = {start: None}

    while heap:
        f, _, g, (r, c) = heapq.heappop(heap)
        if (r, c) in visited:
            continue
        visited.add((r, c))

        if (r, c) == goal:
            path = []
            node = (r, c)
            while node is not None:
                path.append(node)
                node = parent[node]
            path.reverse()
            return path, visited

        for nr, nc in get_neighbors(grid, r, c):
            if (nr, nc) in visited:
                continue
            ng = g + 1
            if ng < g_score.get((nr, nc), float("inf")):
                g_score[(nr, nc)] = ng
                parent[(nr, nc)] = (r, c)
                counter += 1
                h = manhattan((nr, nc), goal)
                heapq.heappush(heap, (ng + h, counter, ng, (nr, nc)))

    return None, visited


def visualize(
    grid: List[List[int]],
    path: Optional[List[Tuple[int, int]]],
    visited: Set[Tuple[int, int]],
    title: str,
) -> None:
    """Draw maze: walls black, path white, start green, goal red, visited blue, solution yellow."""
    rows, cols = len(grid), len(grid[0])
    # Copy for display (use numeric codes for coloring)
    display = np.array([[grid[r][c] for c in range(cols)] for r in range(rows)])

    for (r, c) in visited:
        if display[r][c] not in (START, GOAL):
            display[r][c] = VISITED

    if path:
        for (r, c) in path:
            if display[r][c] not in (START, GOAL):
                display[r][c] = SOLUTION

    # Color map indices:
    # 0 path, 1 wall, 2 start, 3 goal, 4 visited, 5 solution
    colors = [
        (1, 1, 1, 1),      # PATH = white
        (0, 0, 0, 1),      # WALL = black
        (0, 0.8, 0, 1),    # START = green
        (1, 0, 0, 1),      # GOAL = red
        (0.7, 0.85, 1, 1), # VISITED = light blue
        (1, 0.9, 0, 1),    # SOLUTION = yellow
    ]
    from matplotlib.colors import ListedColormap
    custom = ListedColormap(colors)

    fig, ax = plt.subplots(1, 1, figsize=(8, 8))
    ax.imshow(display, cmap=custom, vmin=0, vmax=5)
    ax.set_xticks(range(cols))
    ax.set_yticks(range(rows))
    ax.set_xticklabels([])
    ax.set_yticklabels([])
    ax.set_title(title)
    # Legend
    patches = [
        mpatches.Patch(color=(0, 0.8, 0), label="Start"),
        mpatches.Patch(color=(1, 0, 0), label="Goal"),
        mpatches.Patch(color=(0.7, 0.85, 1), label="Visited"),
        mpatches.Patch(color=(1, 0.9, 0), label="Solution path"),
    ]
    ax.legend(handles=patches, loc="upper left")
    plt.tight_layout()
    plt.show()


def run_play_mode(
    grid: List[List[int]],
    start: Tuple[int, int],
    goal: Tuple[int, int],
) -> None:
    """Interactive mode: use arrow keys or WASD to move through the maze to the goal."""
    rows, cols = len(grid), len(grid[0])
    player = [start[0], start[1]]

    colors = [
        (1, 1, 1, 1),      # PATH = white
        (0, 0, 0, 1),      # WALL = black
        (0, 0.8, 0, 1),    # START = green
        (1, 0, 0, 1),      # GOAL = red
        (0.7, 0.85, 1, 1), # VISITED (unused here)
        (1, 0.9, 0, 1),    # SOLUTION (unused here)
        (0.2, 0.5, 1, 1),  # PLAYER = blue
    ]
    from matplotlib.colors import ListedColormap
    custom = ListedColormap(colors)

    def build_display() -> np.ndarray:
        display = np.array([[grid[r][c] for c in range(cols)] for r in range(rows)])
        display[player[0]][player[1]] = PLAYER
        return display

    fig, ax = plt.subplots(1, 1, figsize=(8, 8))
    im = ax.imshow(build_display(), cmap=custom, vmin=0, vmax=6)
    ax.set_xticks(range(cols))
    ax.set_yticks(range(rows))
    ax.set_xticklabels([])
    ax.set_yticklabels([])
    ax.set_title("Click this window, then use arrow keys or WASD to reach the red goal.")

    def on_key(event) -> None:
        dr, dc = 0, 0
        key = getattr(event, "key", "")
        if key in ("up", "down", "left", "right"):
            if key == "up":    dr = -1
            elif key == "down": dr = 1
            elif key == "left": dc = -1
            elif key == "right": dc = 1
        elif key in ("w", "a", "s", "d"):
            if key == "w": dr = -1
            elif key == "s": dr = 1
            elif key == "a": dc = -1
            elif key == "d": dc = 1
        else:
            return
        nr, nc = player[0] + dr, player[1] + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            cell = grid[nr][nc]
            if cell in (PATH, START, GOAL):
                player[0], player[1] = nr, nc
                im.set_data(build_display())
                if (nr, nc) == goal:
                    ax.set_title("You reached the goal!")
                fig.canvas.draw_idle()

    fig.canvas.mpl_connect("key_press_event", on_key)
    plt.tight_layout()
    plt.show()


def main() -> None:
    print("AI Maze Solver")
    print("=============")
    try:
        size = int(input("Enter maze size (e.g. 15 for 15x15): ").strip() or "15")
    except ValueError:
        size = 15
    size = max(5, min(size, 45))

    maze_count = 0

    while True:
        maze_count += 1
        print()
        print(f"=== Maze {maze_count} of 3 ===")
        print("1) Watch algorithm solve  2) Play maze yourself")
        mode = input("Choice [1]: ").strip() or "1"

        print("Generating maze...")
        grid = generate_maze(size, size)
        start, goal = set_start_goal(grid)

        if mode == "2":
            print("Use arrow keys or WASD to move. Click the maze window first so it has focus.")
            run_play_mode(grid, start, goal)
        else:
            print("Choose algorithm: bfs, dfs, astar")
            choice = input("Algorithm [bfs]: ").strip().lower() or "bfs"
            if choice not in ("bfs", "dfs", "astar"):
                choice = "bfs"

            print(f"Start: {start}, Goal: {goal}")
            print(f"Running {choice.upper()}...")

            if choice == "bfs":
                path, visited = bfs(grid, start, goal)
            elif choice == "dfs":
                path, visited = dfs(grid, start, goal)
            else:
                path, visited = astar(grid, start, goal)

            if path:
                print(f"Path found! Length = {len(path)}, Nodes explored = {len(visited)}")
            else:
                print("No path found (maze should always be solvable with this generator).")

            title = f"Maze Solver – {choice.upper()} (explored {len(visited)} nodes)"
            if path:
                title += f", path length {len(path)}"
            visualize(grid, path, visited, title)

            play = input("Play this same maze yourself? [y/N]: ").strip().lower()
            if play in ("y", "yes"):
                print("Opening play mode. Click the maze window, then use arrow keys or WASD to move.")
                run_play_mode(grid, start, goal)

        print()
        if maze_count >= 3:
            print("You've finished 3 mazes. Bye!")
            return

        keep = input("Do you want to keep playing? [y/N]: ").strip().lower() or "n"
        if keep not in ("y", "yes"):
            print("Thanks for playing. Bye!")
            return

        # Make the next maze a bit harder by increasing the size (capped).
        size = min(45, size + 5)


if __name__ == "__main__":
    main()
