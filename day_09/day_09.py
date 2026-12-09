#!/usr/bin/env python3
''' Advent of Code 2026 - Day 9 '''

def read_grid(filename: str) -> list[list[str]]:
    with open(filename, 'r') as f:
        return [list(line.strip()) for line in f if line.strip()]

def print_grid(grid: list[list[str]]) -> None:
    print("\n".join("".join(row) for row in grid))
    print()

def deduce(grid: list[list[str]], r: int, c: int) -> str:
    h = len(grid)
    w = len(grid[0])

    # -1 = not valid, 0 = possible, 1 = required
    _vu = -1 if r - 1 < 0 else (
        1 if grid[r - 1][c] in '|F7' else (0 if grid[r - 1][c] == '.' else -1)
    )
    _vd = -1 if r + 1 >= h else (
        1 if grid[r + 1][c] in '|LJ' else (0 if grid[r + 1][c] == '.' else -1)
    )
    _vl = -1 if c - 1 < 0 else (
        1 if grid[r][c - 1] in '-FL' else (0 if grid[r][c - 1] == '.' else -1)
    )
    _vr = -1 if c + 1 >= w else (
        1 if grid[r][c + 1] in '-7J' else (0 if grid[r][c + 1] == '.' else -1)
    )

    valid_dirs = sum(d >= 0 for d in (_vu, _vd, _vl, _vr))

    if valid_dirs < 2:
        return '.'

    if valid_dirs == 2:
        if _vu >= 0 and _vd >= 0: return '|'
        if _vl >= 0 and _vr >= 0: return '-'
        if _vu >= 0 and _vl >= 0: return 'J'
        if _vu >= 0 and _vr >= 0: return 'L'
        if _vd >= 0 and _vl >= 0: return '7'
        if _vd >= 0 and _vr >= 0: return 'F'

    # valid_dirs > 2: check for 2 required incoming connections
    if _vu == 1 and _vd == 1: return '|'
    if _vu == 1 and _vl == 1: return 'J'
    if _vu == 1 and _vr == 1: return 'L'
    if _vd == 1 and _vl == 1: return '7'
    if _vd == 1 and _vr == 1: return 'F'
    if _vl == 1 and _vr == 1: return '-'

    return '.'

def solve_grid(grid: list[list[str]]) -> list[list[str]]:
    h, w = len(grid), len(grid[0])
    changed = True

    while changed:
        changed = False
        for r in range(h):
            for c in range(w):
                if grid[r][c] == '.':
                    t = deduce(grid, r, c)
                    if t != '.':
                        grid[r][c] = t
                        changed = True
    return grid

def price_grid(grid: list) -> int:
    h, w = len(grid), len(grid[0])
    tot_time = 0
    for r in range(h):
        for c in range(w):
            if   grid[r][c] == '.': continue # no cost
            elif grid[r][c] == '#': continue # no cost
            elif grid[r][c] == '|': t0 = 2
            elif grid[r][c] == '-': t0 = 3
            elif grid[r][c] == 'F': t0 = 5
            elif grid[r][c] == '7': t0 = 7
            elif grid[r][c] == 'L': t0 = 11
            elif grid[r][c] == 'J': t0 = 13

            t1 = r
            t2 = c*1000
            time = t0*(1+t1+t2)
            tot_time += time
            print(f'{r},{c} => {grid[r][c]} => {t0} {t1} {t2} {time} {tot_time}')

    return tot_time

def part1(filename: str) -> None:
    grid = read_grid(filename)
    print_grid(grid)

    grid = solve_grid(grid)
    print_grid(grid)

    cost = price_grid(grid)
    print(cost)

if __name__ == '__main__':
    part1('input.txt')