#!/usr/bin/env python3
''' Advent of Code 2026 - Day 5 '''

from itertools import product
import re
import logging
logger = logging.getLogger(__name__)

# I'm really bad at RE, so I had to cheat a little on this.
BUTTON_PATTERN = re.compile(
    r"\["
    r"(?:"
    r"(?P<index>\d+)"               # [A]
    r"|/(?P<slash>\d+)"             # [/A]
    r"|\*(?P<star>\d+)"             # [*A]
    r"|(?P<from>\d+)->(?P<to>\d+)"  # [A->B]
    r"|(?P<oct>oct)"                # [oct]
    r"|(?P<bksp>bksp)"              # [bksp]
    r")"
    r"\]"
)

def parse_button(button: str):
    match = BUTTON_PATTERN.fullmatch(button)
    if not match:
        raise ValueError(f"Unknown button format: {button!r}")

    kind = match.lastgroup
    if kind == "index":
        return ("index", int(match.group("index")))
    elif kind == "star":
        return ("star", int(match.group("star")))
    elif kind == "slash":
        return ("slash", int(match.group("slash")))    
    elif kind == "to":
        return ("move", (int(match.group("from")), int(match.group("to"))))
    elif kind == "oct":
        return ("oct", None)
    elif kind == "bksp":
        return ("bksp", None)

def press_button(input: int, button: str) -> int:
    operator, value = parse_button(button)

    if operator == "index":
        # print(f"Select index: {value}")
        ret = int(str(input) + str(value))
    
    elif operator == "star":
        # print(f"Star operation on: {value}")
        ret = (input * value)
    
    elif operator == "slash":
        # print(f"Slash operation on: {value}")
        ret = (input // value)
    
    elif operator == "move":
        src, dst = value
        # print(f"Move from {src} to {dst}")
        ret = int(str(input).replace(str(src), str(dst)))
        
    elif operator == "oct":
        # print("trigger octave")
        ret = int(f"{input:o}")
    
    elif operator == "bksp":
        # print("trigger backspace")
        if input < 10:
            ret = 0
        else:
            ret = int(str(input)[:-1])

    # print(input, operator, value, ret)
    return ret

def part1(filename: str) -> None:
    total = 0
    buttons = []
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            buttons = line.strip().split(' ')

        results = {}

        for r in range(1, 3+1):
            for combo in product(buttons, repeat=r):
                val = 0
                for press in combo:
                    val = press_button(val, press)
                results[val] = combo

        results_s = dict(sorted(results.items()))
        print(results_s.keys())
        total = sum(results.keys())

        print(f'Part 1 => {total}')

def part2(filename: str) -> None:

    total = 0
    buttons = []
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            buttons = line.strip().split(' ')

        seen = {0}
        frontier = [0]

        while frontier:
            nxt = []
            
            # for every number we can reach, starting with 0 ...
            for v in frontier: 
                
                # press each button once and log the results.
                for b in buttons: 
                    n = press_button(v,b)
                    
                    # if it's more than 4 digits, skip this result.
                    if n > 9999: 
                        continue
                    
                    # if it's a result we haven't seen, mark it as seen 
                    # and add it to the list of numbers to test.
                    if n not in seen:
                        seen.add(n)
                        nxt.append(n)

            # update the list of frontier numbers to test.
            # repeat until we stop finding new numbers.
            frontier = nxt
        
        total = sum(seen)
        print(f'Part 2 => {total}')

if __name__ == '__main__':
    part1('input.txt')
    part2('input.txt')