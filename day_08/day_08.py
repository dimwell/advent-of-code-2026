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

    # find and return the nth char in the extended string
    # this is based on triangular numbers 
    # https://en.wikipedia.org/wiki/triangular_number
    def f(n):
        if n <= len(seed):
            # -1 offset because python is 0-based
            return seed[n-1]
        
        k = (1 + isqrt(8 * (n - len(seed)) - 1)) // 2
        
        # adjust for the reversal pattern in every extension
        j = n - (len(seed) + (k*(k-1))//2)

        # make it recursive. this lets you trace the value at the given location, 
        # through each reversal and extension, back to the original seed.
        return f(2*k-j)
    
    pwd = []
    for i in range(length):
        pwd.append(f(big_start+i))

    return ''.join(pwd)

if __name__ == '__main__':

    print(f"Part 1 => {get_pwd('example.txt', 0)}")
    print(f"Part 1 => {get_pwd('input.txt'  , 0)}")

    print(f"Part 2 => {get_pwd('example.txt', 100000000000000)}")
    print(f"Part 2 => {get_pwd('input.txt'  , 100000000000000)}")
