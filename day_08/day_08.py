#!/usr/bin/env python3
''' Advent of Code 2026 - Day 8 '''

from math import isqrt

def get_pwd(filename: str, start_offset: int) -> str:
    with open(filename, 'r', encoding='utf-8') as f:
        lines = f.read().splitlines()

    seed   = lines[0].split(' ')[-1]
    start  = int(lines[1].split(' ')[-1])
    length = int(lines[2].split(' ')[-1])

    big_start = start + start_offset

    seed_len = len(seed)

    # find and return the char at position pos (1-based) in the extended string
    # this is based on triangular numbers
    # https://en.wikipedia.org/wiki/triangular_number
    def char_at(pos):
        if pos <= seed_len:
            # -1 offset because python is 0-based
            return seed[pos-1]

        # which extension step added this position
        step = (1 + isqrt(8 * (pos - seed_len) - 1)) // 2

        # position within that step's block (1..step)
        offset = pos - (seed_len + (step*(step-1))//2)

        # block `step` copied positions step..2*step-1 in reverse,
        # so offset maps back to 2*step - offset.
        # make it recursive. this lets you trace the value at the given location,
        # through each reversal and extension, back to the original seed.
        return char_at(2*step - offset)

    return ''.join(char_at(big_start + i) for i in range(length))

if __name__ == '__main__':

    print(f"Part 1 => {get_pwd('example.txt', 0)}")
    print(f"Part 1 => {get_pwd('input.txt'  , 0)}")

    print(f"Part 2 => {get_pwd('example.txt', 100000000000000)}")
    print(f"Part 2 => {get_pwd('input.txt'  , 100000000000000)}")
