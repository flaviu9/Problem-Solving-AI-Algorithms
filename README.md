# Problem Solving

A collection of Python implementations covering 7 problem-solving algorithm families, from classical graph search to SAT solving and dynamic programming.

## Sessions Overview

| Session | Topic | File |
|---|---|---|
| 1 | BFS Grid Pathfinding | `bfs.py` |
| 2 | A\* with Heuristic Comparison | `astar.py` |
| 3 | 1D Hill Climbing | `local_search_climbing.py` |
| 4 | Minimax (Tic-Tac-Toe) | `adv_search_rand.py` |
| 5 | CSP vs DFS Sudoku | `CSP_sudoku.py` |
| 6 | SAT — Zebra-Style Logic Puzzle | `sat_4.py` |
| 7 | Subset Sum (Dynamic Programming) | `Session7.py` |

## Session Descriptions

### Session 1 — BFS Pathfinding
BFS on a 20×20 grid with configurable obstacle layouts (narrow corridor, maze, open grid). Demonstrates shortest-path guarantees in unweighted environments and how neighbor ordering affects path shape.

### Session 2 — A\* and Heuristic Evaluation
A\* with 5 heuristics: zero, Manhattan, weighted Manhattan (w=0.5 and w=2.0), Euclidean, and squared Euclidean. Compares nodes explored and path length across heuristics on the same grid.

### Session 3 — Hill Climbing (1D)
Greedy local search on a custom 5-hill landscape. Shows how starting position and step size determine which local maximum is reached, and why global optima are not guaranteed.

### Session 4 — Adversarial Search (Minimax)
Minimax for Tic-Tac-Toe with deterministic tie-breaking (center → corners → edges). AI vs AI always ends in a draw. Supports human / random / AI player modes via config flags.

### Session 5 — CSP vs DFS Sudoku
Solves Sudoku using both a CSP library (python-constraint) and a custom DFS backtracker. Tests three scenarios: unique solution, multiple solutions, and no solution. Reports solution count and runtime for each.

### Session 6 — SAT Logic Puzzle
A Zebra-style puzzle (4 girls, 4 categories, 10 clues) encoded as Boolean SAT clauses and solved with Glucose3 via PySAT. Encodes exactly-one, adjacency, ordering, and equivalence constraints.

### Session 7 — Subset Sum (DP)
Dynamic programming solution for the subset sum problem on a dataset of 1000 integers with target 66,666. Includes subset reconstruction. Discusses trade-offs vs DFS, greedy, and meet-in-the-middle approaches.

## Key Findings

- **BFS vs A\***: Manhattan heuristic reduces node expansions significantly; weighted Manhattan (w>1) is faster but loses optimality
- **Hill Climbing**: outcome entirely depends on starting point — cannot escape local maxima
- **Minimax**: guarantees optimal play; deterministic tie-breaking makes behavior reproducible
- **CSP vs DFS**: CSP enumerates all solutions naturally; DFS is faster but stops at the first
- **SAT**: extremely fast on structured puzzles, but encoding correctness is critical
- **DP (Subset Sum)**: exact and complete, but memory scales with O(n × target)

## Stack

Python · NumPy · Matplotlib · Pygame · python-constraint · PySAT (Glucose3)

## Install dependencies
```bash
pip install numpy matplotlib pygame python-constraint python-sat
```

## Report

Full analysis available in `PracticeReport_ProblemSolving_FlaviuDetesan.pdf`

## Report

Full analysis available in `PracticeReport_ProblemSolving_FlaviuDetesan.pdf`
