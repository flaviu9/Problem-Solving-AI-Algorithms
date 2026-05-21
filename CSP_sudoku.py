from constraint import Problem, AllDifferentConstraint
import time

PUZZLE = [
    [0, 0, 0, 2, 6, 0, 7, 0, 1],
    [6, 8, 0, 0, 7, 0, 0, 9, 0],
    [1, 9, 0, 0, 0, 4, 5, 0, 0],

    [8, 2, 0, 1, 0, 0, 0, 4, 0],
    [0, 0, 4, 6, 0, 2, 9, 0, 0],
    [0, 5, 0, 0, 0, 3, 0, 2, 8],

    [0, 0, 9, 3, 0, 0, 0, 7, 4],
    [0, 4, 0, 0, 5, 0, 0, 3, 6],
    [7, 0, 3, 0, 1, 8, 0, 0, 0],
]


def print_grid(solution):
    for r in range(9):
        row = [str(solution[(r, c)]) for c in range(9)]
        line = " ".join(row[0:3]) + " | " + " ".join(row[3:6]) + " | " + " ".join(row[6:9])
        print(line)
        if r in {2, 5}:
            print("-" * len(line))


def solve_sudoku(puzzle):
    problem = Problem()
    cells = [(r, c) for r in range(9) for c in range(9)]

    for r, c in cells:
        if puzzle[r][c] != 0:
            problem.addVariable((r, c), [puzzle[r][c]])
        else:
            problem.addVariable((r, c), range(1, 10))

    for r in range(9):
        problem.addConstraint(AllDifferentConstraint(), [(r, c) for c in range(9)])

    for c in range(9):
        problem.addConstraint(AllDifferentConstraint(), [(r, c) for r in range(9)])

    for br in range(0, 9, 3):
        for bc in range(0, 9, 3):
            box = [(r, c) for r in range(br, br + 3) for c in range(bc, bc + 3)]
            problem.addConstraint(AllDifferentConstraint(), box)

    return problem.getSolutions()


def dfs_sudoku(puzzle):
    grid = [row[:] for row in puzzle]

    def is_valid(r, c, val):
        for k in range(9):
            if grid[r][k] == val:
                return False
            if grid[k][c] == val:
                return False

        br = (r // 3) * 3
        bc = (c // 3) * 3
        for rr in range(br, br + 3):
            for cc in range(bc, bc + 3):
                if grid[rr][cc] == val:
                    return False

        return True

    def find_empty():
        for r in range(9):
            for c in range(9):
                if grid[r][c] == 0:
                    return r, c
        return None

    def backtrack():
        empty = find_empty()
        if empty is None:
            return True

        r, c = empty
        for val in range(1, 10):
            if is_valid(r, c, val):
                grid[r][c] = val
                if backtrack():
                    return True
                grid[r][c] = 0

        return False

    ok = backtrack()
    if not ok:
        return None

    solution = {(r, c): grid[r][c] for r in range(9) for c in range(9)}
    return solution


def make_no_solution(puzzle):
    bad = [row[:] for row in puzzle]
    bad[0][0] = 6
    bad[0][1] = 6
    return bad


def make_multiple_solutions(puzzle):
    multi = [row[:] for row in puzzle]
    multi[0][3] = 0
    multi[1][0] = 0
    multi[2][0] = 0
    return multi


if __name__ == "__main__":
    scenarios = [
        ("Original puzzle", PUZZLE),
        ("Multiple solutions puzzle (modified)", make_multiple_solutions(PUZZLE)),
        ("No-solution puzzle (modified)", make_no_solution(PUZZLE)),
    ]

    for name, puzzle in scenarios:
        print("=" * 60)
        print(name)

        # --- CSP solver ---
        t0 = time.perf_counter()
        solutions = solve_sudoku(puzzle)
        t1 = time.perf_counter()

        print(f"CSP: solutions found = {len(solutions)} | time = {(t1 - t0):.6f}s")
        if solutions:
            print("CSP: first solution:")
            print_grid(solutions[0])
        else:
            print("CSP: no solution.")

        # --- DFS solver ---
        t0 = time.perf_counter()
        dfs_solution = dfs_sudoku(puzzle)
        t1 = time.perf_counter()

        print(f"DFS: solution found = {1 if dfs_solution else 0} | time = {(t1 - t0):.6f}s")
        if dfs_solution:
            print("DFS: solution:")
            print_grid(dfs_solution)
        else:
            print("DFS: no solution.")