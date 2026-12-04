#!/usr/bin/env python3
''' 
  Advent of Code 2026 - Day 4 
  WARNING: This works for the specific provided input, but it fails as a general solution.
'''

import itertools
import fnmatch
import logging

logger = logging.getLogger(__name__)
valid_colors = 'roygbv'

# brute force
def part1(filename: str) -> None:
    with open(filename, 'r', encoding='utf-8') as f:
        total = 0

        for line in f:
            line = line.strip()

            tgt_l = len(line)
            tgt_c = ''
            
            for c in valid_colors:
                if c in line:
                    tgt_c += c

            # special case: no known colors
            if len(tgt_c) == 0:
                tgt_c = 'r'

            #logger.debug('input: %s => %i %s', line, tgt_l, tgt_c)

            # brute force!
            found = False
            for r in range(1, tgt_l + 1):
                for p in itertools.product(tgt_c, repeat=r):
                    inst = ''.join(p) # candidate instruction
                    test = (inst * (tgt_l // len(inst) + 1))[:tgt_l]
                    if fnmatch.fnmatch(test, line):
                        cost = len(inst)
                        total += len(inst)
                        logger.debug('match found: %s == %s ; pattern = %s ; cost = %i, total = %i', line, test, inst, cost, total)
                        found = True

                    if found: break
                if found: break

        print(f'Part 1 => {total}')

# slightly less brute force
def part2(filename: str) -> None:
    with open(filename, 'r', encoding='utf-8') as f:
        bc = ''

        for line in f:
            line = line.strip()
            bc = bc + line

        # barcode length and valid colors
        bc_l = len(bc)
        bc_c = ''.join(c for c in valid_colors if c in bc) or 'r'

        logger.debug('barcode = %s', bc)
        logger.debug('barcode length = %i', bc_l)

        # loop over growing substrings to find pattern in barcode.
        for r in range(1, bc_l):
            inst = bc[:r]
            test = (inst * (bc_l // len(inst) + 1))[:bc_l]

            # all-wildcard test is not useful.
            if not any(color in test for color in bc_c):
                continue

            match = True
            for r2 in range(bc_l):
                c1 = test[r2]
                c2 = bc[r2]
                
                if c1 == '?': continue
                if c2 == '?': continue
                if c1 == c2 : continue                
                match = False

            if match:
                logger.debug('*** pass: %s == %s ; pattern = %s', bc, test, inst)
                print (f'Part 2 => {len(inst)}')
                break
            else:
                logger.debug('    fail: %s == %s ; pattern = %s', bc, test, inst)

if __name__ == '__main__':
    # change to logging.DEBUG to see the trace output
    logging.basicConfig(level=logging.INFO, format='%(levelname)s %(funcName)s: %(message)s')
    # logging.basicConfig(level=logging.DEBUG, format='%(levelname)s %(funcName)s: %(message)s')

    # part1('example1.txt')
    part1('input.txt')

    # part2('example2.txt')
    part2('input.txt')
