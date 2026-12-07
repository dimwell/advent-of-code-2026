#!/usr/bin/env python3
''' Advent of Code 2026 - Day 4 '''

import logging
logger = logging.getLogger(__name__)

def pattern_fits(s: str, length: int) -> bool:
    ''' Can a repeating pattern of this length produce s? ('?' matches anything) '''
    pattern = ['?'] * length  # colors we've worked out so far

    for i, c in enumerate(s):
        if c == '?':
            continue  # a wildcard fits any color

        slot = i % length  # which position in the pattern this character comes from

        if pattern[slot] == '?':
            pattern[slot] = c  # first time we've seen this slot: remember its color
        elif pattern[slot] != c:
            return False  # this slot already has a different color

    return True


def shortest_pattern(s: str) -> int:
    ''' Length of the shortest repeating pattern that produces s. '''
    for length in range(1, len(s) + 1):
        if pattern_fits(s, length):
            return length
    return 0  # only reached for an empty string


def part1(filename: str) -> int:
    total = 0
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            barcode = line.strip()
            cost = shortest_pattern(barcode)
            total += cost
            logger.debug('%s => cost %i, total %i', barcode, cost, total)
    return total


def part2(filename: str) -> int:
    barcode = ''
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            barcode += line.strip()
    logger.debug('barcode length = %i', len(barcode))
    return shortest_pattern(barcode)


if __name__ == '__main__':
    # change to logging.DEBUG to see the trace output
    logging.basicConfig(level=logging.DEBUG, format='%(levelname)s %(funcName)s: %(message)s')
    #logging.basicConfig(level=logging.INFO, format='%(levelname)s %(funcName)s: %(message)s')

    # print(f"Part 1 (example) => {part1('example1.txt')}")
    # print(f"Part 2 (example) => {part2('example2.txt')}")

    print(f"Part 1 => {part1('input.txt')}")
    print(f"Part 2 => {part2('input.txt')}")
