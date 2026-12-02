#!/usr/bin/env python3
''' Advent of Code 2026 - Day 1 '''

def main() -> None:
    data = {} # dictionary

    with open('day_01_input.txt', 'r', encoding='utf-8') as file:
        for line in file:
            n = int(line.strip())
            data[n] = data.get(n, 0) + 1

    sorted_data = dict(sorted(data.items(), key=lambda item: item[1], reverse=True))
    keys = list(sorted_data.keys())

    a,b,c = keys[:3]
    x,y,z = keys[-3:]

    ans1 = a * b * c
    ans2 = x * y * z

    print(f'Part 1 => {a} * {b} * {c} = {ans1}')
    print(f'Part 2 => {x} * {y} * {z} = {ans2}') 

if __name__ == '__main__':
    main()
