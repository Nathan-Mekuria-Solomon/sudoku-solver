from sudoku import *
import pandas as pd

def sudoku_solver(puzzle):
    grid = [(i, j) for i in range(9) for j in range(9)]

    neighbors = {}
    for r, c in grid:
        neighbors[(r, c)] = {
            (i, j)
            for i in range(9) for j in range(9)
            if (i == r or j == c or (i//3, j//3) == (r//3, c//3))
            and (i, j) != (r, c)
        }

    domains = {}
    for cell in grid:
        if cell in puzzle:
            domains[cell] = set(puzzle[cell])   # COPY
        else:
            domains[cell] = {1,2,3,4,5,6,7,8,9}

    result = search(domains, neighbors)

    if result is None:
        print("Puzzle cannot be solved.")
        return

    grid_vis = [
        [next(iter(result[(i, j)])) for j in range(9)]
        for i in range(9)
    ]

    return grid_vis


# Style function
def print_sudoku(grid):
    for r in range(9):
        if r % 3 == 0 and r != 0:
            print("-" * 21)

        for c in range(9):
            if c % 3 == 0 and c != 0:
                print("|", end=" ")

            value = grid[r][c]
            print(value if value != 0 else ".", end=" ")

        print()


puzzle = {(0, 0) : {2}, (0, 2) : {7}, 
          (1, 0) : {8}, (1, 2) : {3}, (1, 4) : {1}, (1, 6) : {4}, (1, 7) : {5},
          (2, 1) : {4}, (2, 2) : {6}, (2, 3) : {9}, (2, 4) : {3}, (2, 6) : {7},
          (3, 1) : {2}, (3, 4) : {9}, (3, 8) : {1},
          (4, 5) : {3}, (4, 6) : {6}, (4, 7) : {9},
          (5, 0) : {3}, (5, 3) : {4}, (5, 6) : {5}, (5, 8) : {8},
          (6, 0) : {4}, (6, 2) : {2}, (6, 3) : {3}, (6, 5) : {9}, (6, 6) : {8},
          (7, 4) : {2}, (7, 6) : {9}, (7, 7) : {4}, (7, 8) : {7},
          (8, 1) : {8}, (8, 3) : {5}
          }

puzzle_2 = {(0, 0) : {1}}
soln = sudoku_solver(puzzle)
print_sudoku(soln)