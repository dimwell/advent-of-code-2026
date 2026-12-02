#!/usr/bin/env python3
''' Advent of Code 2026 - Day 2 '''

waypoints = 'roygbv'

def traverse(line: str) -> int:
    steps_total = 0
    pos = 0 # initial location in waypoint list

    for char in line:
        steps = 0
        while True:
            steps = steps + 1
            pos = pos + 1
            pos = pos % len(waypoints)

            if waypoints[pos] == char:
                steps_total = steps_total + steps
                break

    return steps_total

def sort_max(line: str) -> str:
    
    char_freq = {}
    for char in line:
        char_freq[char] = char_freq.get(char, 0) + 1

    max_line = ''
    for char in 'rvbgyo':
        if char in char_freq:
            for _ in range(char_freq[char]):
                max_line = max_line + char

    return max_line

def part1(filename: str) -> None:
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            steps_total = traverse(line)
            print(f'Part 1 => {steps_total} steps')

def part2(filename: str) -> None:
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            steps_total = traverse(sort_max(line))
            print(f'Part 2 => {steps_total} steps')

if __name__ == '__main__':
    # part1('example1.txt')
    part1('input.txt')

    # part2('example2.txt')
    part2('input.txt')
