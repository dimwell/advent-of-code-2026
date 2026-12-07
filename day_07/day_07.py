#!/usr/bin/env python3
''' Advent of Code 2026 - Day 7 '''

from enum import Enum
import z3

class Location_Type(Enum):
    IS_AT = 1
    IS_BETWEEN = 2
    IS_OFFSET = 3
    UNKONWN = 4

class Location:
    def __init__(self, _name, _type: Location_Type):
        self.name = _name
        self.type = _type
        self.known = False
        
        self.x = None
        self.y = None
        
        self.wp1 = None
        self.wp2 = None
        
        self.ref = None
        self.xoff = None
        self.yoff = None

    def get_name(self) -> str:
        return self.name

    def get_loc(self) -> tuple[int,int]:
        if self.x == None: return None
        if self.y == None: return None
        return (self.x, self.y)

    def get_waypoints(self) -> tuple[str, str]:
        return (self.wp1, self.wp2)

    def get_refpoint(self) -> tuple[str, int, int]:
        return (self.ref, self.xoff, self.yoff)
    
    def get_type(self) -> Location_Type:
        return self.type

    def is_known(self) -> bool:
        return self.known

    def set_loc(self, _x, _y) -> None:
        self.x = _x
        self.y = _y
        self.known = True

    def set_between(self, _wp1: str, _wp2: str) -> None:
        self.wp1 = _wp1
        self.wp2 = _wp2

    def set_offset(self, _ref: str, _xoff: int, _yoff: int) -> None:
        self.ref = _ref
        self.xoff = _xoff
        self.yoff = _yoff

def parse_line(line: str):
    words = line.split()
    name = words[0]
    
    if words[1] == "is" and words[2] == "at":
        loc = words[3].split(',')
        x = int(loc[0])
        y = int(loc[1])

        l = Location(name, Location_Type.IS_AT)
        l.set_loc(x, y)
        return l

    elif words[3] == "from":
        ref = words[4]
        offset = words[2].split(',')
        xoff = int(offset[0])
        yoff = int(offset[1])

        l = Location(name, Location_Type.IS_OFFSET)
        l.set_offset(ref, xoff, yoff)
        return l

    elif words[2] == "between":
        # wp = waypoint
        wp1 = words[3]
        wp2 = words[5]

        l = Location(name, Location_Type.IS_BETWEEN)
        l.set_between(wp1, wp2)
        return l

    else:
        print("COMMAND TYPE NOT FOUND", line)


def part1(filename: str) -> None:
    with open(filename, 'r', encoding='utf-8') as f:
        all_locs = {}

        for line in f:
            loc = parse_line(line.strip())
            _name = loc.get_name()
            #print(_name)
            all_locs[_name] = loc

        # @TODO: PRUNE THE LOCATION LIST.

        # SOLVE THE LOCATION LIST.
        updating = True
        while updating:
            # assume we're done, then change if not.
            updating = False

            for loc in all_locs:
                ll = all_locs[loc]
                lt = ll.get_type()

                if ll.is_known():
                    # print(f'{ll.get_name()} is solved. skipping.')
                    continue

                if lt == Location_Type.IS_BETWEEN:
                    _wp1, _wp2 = ll.get_waypoints()

                    if _wp1 not in all_locs:
                        continue

                    if _wp2 not in all_locs:
                        continue

                    wp1 = all_locs[_wp1]
                    wp2 = all_locs[_wp2]

                    if wp1.is_known() and wp2.is_known():
                        x1, y1 = wp1.get_loc()
                        x2, y2 = wp2.get_loc()

                        x = (x1+x2)/2
                        y = (y1+y2)/2

                        if x is not None:
                            if y is not None:
                                updating = True
                                ll.set_loc(x,y)

                if lt == Location_Type.IS_OFFSET:
                    _refpt, xoff, yoff = ll.get_refpoint()
                    
                    if _refpt not in all_locs:
                        continue

                    refpt = all_locs[_refpt]
                    if refpt.is_known():
                        x1, y1 = refpt.get_loc()
                        x = x1 + xoff
                        y = y1 + yoff

                        if x is not None:
                            if y is not None:
                                updating = True
                                ll.set_loc(x,y)

        ans = all_locs['X'].get_loc()
        print(f'Part 1 => {ans}')

def part2(filename: str) -> None:
    with open(filename, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f.readlines()]

    locations = dict()
    solver = z3.Solver()
    # thanks to r/adventofcode for the z3 tip.
    
    def get(n):
            if n not in locations:
                locations[n] = (z3.Real(f'{n}_x'), z3.Real(f'{n}_y'))
            return locations[n]

    for line in lines:
        if 'is at' in line:
            parts = line.split(' ')
            
            name = parts[0]
            loc = parts[3].split(',')
            x = int(loc[0])
            y = int(loc[1])
            
            node = get(name)
            solver.add(node[0] == x) # node x
            solver.add(node[1] == y) # node y

        elif 'between' in line:
            parts = line.split(' ')

            node  = get(parts[0])
            start = get(parts[3])
            end   = get(parts[5])
            
            solver.add(node[0] == ((start[0] + end[0]) / 2)) # node x
            solver.add(node[1] == ((start[1] + end[1]) / 2)) # node y

        elif 'from' in line and 'is' in line:
            parts = line.split(' ')
            name = parts[0]

            offset = parts[2].split(',')
            xoff = int(offset[0])
            yoff = int(offset[1])

            node  = get(parts[0])
            start = get(parts[4])

            solver.add(node[0] == (start[0] + xoff)) # node x
            solver.add(node[1] == (start[1] + yoff)) # node y

        else:
            # error in input parsing!
            assert False

    # we just set up a huge set of linear equations.
    # ... and now we're going to let z3 solve it.
    assert solver.check() == z3.sat
    model = solver.model()

    Xx, Xy = get('X')
    print(f'Part 2 => {model.evaluate(Xx)}, {model.evaluate(Xy)}')

if __name__ == '__main__':
    #part1('example.txt')
    #part1('input.txt')

    # part2('example.txt')
    part2('input.txt')
