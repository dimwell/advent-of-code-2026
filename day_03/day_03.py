#!/usr/bin/env python3
''' Advent of Code 2026 - Day 3 '''

import logging

logger = logging.getLogger(__name__)

def find1(grid: list, r: int, c: int, w: int, h: int) -> int:
    count = 0

    logger.debug('starting: r=%d, c=%d, h=%d, w=%d', r, c, h, w)

    # grow the square down and right until it hits the bottom or right wall
    for n in range(1, min(h-r, w-c)):
        logger.debug('checking: r=%d, c=%d len=%d', r, c, n)

        # check across and down for other corners
        v = [grid[r][c], grid[r+n][c], grid[r][c+n], grid[r+n][c+n]]
        logger.debug('corners: %s', ' '.join(v))
        if '.' in v:
            continue

        logger.debug('found: r=%d, c=%d len=%d', r, c, n)
        count += 1

    return count

def find2(grid: list, r: int, c: int, w: int, h: int) -> int:
    logger.debug('starting at loc: r=%d, c=%d', r, c)

    # check grid-aligned squares from this start point.
    # we get this for free from part 1. :)
    count = find1(grid, r, c, w, h)

    # checking for rotated squares ...
    # find for all # in front AND below.
    for r2 in range(r+1, h):
        for c2 in range(c+1, w):
            if grid[r2][c2] != '#':
                continue
            logger.debug('found candidate: r=%d, c=%d, r2=%d, c2=%d', r, c, r2, c2)

            # calculate offset from starting point to candidate.
            dr = r2-r
            dc = c2-c
            logger.debug('dr=%d, dc=%d', dr, dc)

            corners = [
                (r, c),
                (r+dr, c+dc),       # move right and down from the start
                (r+dr+dc, c+dc-dr), # move down and left from there
                (r+dc, c-dr),       # move up and left from there
            ]
            logger.debug('corners: %s', corners)

            # make sure we're still on the map in all cases
            if not all(0 <= cr < h and 0 <= cc < w for cr, cc in corners):
                logger.debug('out of bounds.')
                continue

            if '.' in [grid[cr][cc] for cr, cc in corners]:
                continue

            logger.debug('*** FOUND SQUARE!')
            count += 1

    return count

def read_grid(filename: str) -> list:
    with open(filename, 'r') as f:
        return [line.strip() for line in f.readlines()]

def solve(filename: str, finder, label: str) -> None:
    grid = read_grid(filename)

    h = len(grid)
    w = len(grid[0])

    count = 0
    for r in range(h):
        for c in range(w):
            if grid[r][c] == '#':
                count += finder(grid, r, c, w, h)

    print(f'{label} => {filename}, {count}')

def part1(filename: str) -> None:
    solve(filename, find1, 'Part 1')

def part2(filename: str) -> None:
    solve(filename, find2, 'Part 2')

if __name__ == '__main__':
    # change to logging.DEBUG to see the trace output
    logging.basicConfig(level=logging.INFO, format='%(levelname)s %(funcName)s: %(message)s')

    # for i in range(1,11,1):
    #     part1(f'example_p1_{i}.txt')
    
    # for i in range(1,9,1):
    #     part2(f'example_p2_{i}.txt')

    part1('input.txt')
    part2('input.txt')
    