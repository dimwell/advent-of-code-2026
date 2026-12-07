#!/usr/bin/env python3
''' Advent of Code 2026 - Day 6 '''

from collections import defaultdict
from itertools import permutations
import math
import logging

logger = logging.getLogger(__name__)

class BidirectionalGraph:
    def __init__(self):
        # map each node to a set of connected neighbors
        self.adj = defaultdict(set)

    def add_edge(self, u, v):
        logger.debug('adding connection. u=%i, v=%i', u, v)
        self.adj[u].add(v)
        self.adj[v].add(u)

    def remove_edge(self, u, v):
        logger.debug('removing connection. u=%i, v=%i', u, v)
        self.adj[u].discard(v)
        self.adj[v].discard(u)

    def get_neighbors(self, node):
        return self.adj[node]

    def remove_node(self, u):
        logger.debug('removing node: %i', u)

        # remove the edges.
        edges = self.adj[u].copy()
        for edge in edges:
            self.remove_edge(u, edge)

        # then pop the node itself.
        self.adj.pop(u)

    def peel_outer(self):
        outer = []

        # build the list
        for node in self.adj:
            if len(self.get_neighbors(node)) < 4:
                outer.append(node)

        for node in outer:
            self.remove_node(node)

    def is_edge(self, node) -> bool:
        if len(self.adj[node]) == 3:
            return True
        return False

    def is_corner(self, node) -> bool:
        if len(self.adj[node]) == 2:
            return True
        return False

    def get_range(self, start, finish) -> int:
        if start == finish:
            return 0

        # breadth first search.
        seen = {start}
        frontier = [start]
        distance = 1

        while frontier:
            # make a list of nodes to check on the next loop.
            nxt = [] 

            for node in frontier:

                for neighbor in self.adj[node]:

                    if neighbor == finish:
                        return distance

                    if neighbor not in seen:
                        seen.add(neighbor)
                        nxt.append(neighbor)
                
            frontier = nxt
            distance += 1               


    def get_corners(self) -> list:
        corners = []
        
        for n in self.adj:
            if len(self.adj[n]) == 2:
                corners.append(n)
        
        return corners

    def size(self):
        return len(self.adj)

    def print(self):
        for node in self.adj:
            print(node)

def load_graph(filename: str) -> BidirectionalGraph:
    graph = BidirectionalGraph()

    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:

            line = line.strip()
            node, neighbors = line.split('-')

            for neighbor in neighbors.split(','):
                graph.add_edge(int(node), int(neighbor))

    return graph

def part1(filename: str) -> None:
    graph = load_graph(filename)

    while graph.size() > 1:
        graph.peel_outer()

    print(f'Part 1 => {graph.print()}')

def get_rc(node: int, cA: int, cB: int, graph: BidirectionalGraph) -> list:

    dA = graph.get_range(node, cA)
    dB = graph.get_range(node, cB)

    print(dA,dB)
    
    W = math.isqrt(graph.size())    
    r = (dA + dB - (W-1)) // 2
    c = (dA - dB + (W-1)) // 2

    return [r,c]

def part2(filename: str, tgt_node: int, known_locs: dict) -> None:
    graph = load_graph(filename)

    # get the node id for the 4 corners.
    corners = graph.get_corners()

    # determine corner orientation
    sorted_corners = {}
    r_offset = 0
    c_offset = 0

    for p in list(permutations(corners)):
        print(p)
        test_coords = {}
        for loc in [1,2,3]:
            test_coords[loc] = get_rc(loc, p[0], p[1], graph)

        # known offsets for r,c
        r1k = known_locs[1][0] - known_locs[2][0]
        r2k = known_locs[1][0] - known_locs[3][0]
        c1k = known_locs[1][1] - known_locs[2][1]
        c2k = known_locs[1][1] - known_locs[3][1]

        # test case offsets for r,c
        r1t = test_coords[1][0] - test_coords[2][0]
        r2t = test_coords[1][0] - test_coords[3][0]
        c1t = test_coords[1][1] - test_coords[2][1]
        c2t = test_coords[1][1] - test_coords[3][1]

        # check
        if r1k != r1t: continue
        if r2k != r2t: continue
        if c1k != c1t: continue
        if c2k != c2t: continue

        # if known == test, we found the correct orientation
        sorted_corners = p
        r_offset = known_locs[1][0] - test_coords[1][0]
        c_offset = known_locs[1][1] - test_coords[1][1]
        break

    print(f'orientation found: {corners} => {sorted_corners}')

    # get row,col (r,c) for query point.
    r, c = get_rc(tgt_node, sorted_corners[0], sorted_corners[1], graph)
    r += r_offset
    c += c_offset
    
    print(r,c)

#    print(f'Part 2 => {None}')

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO, format='%(levelname)s %(funcName)s: %(message)s')

    #part1('example.txt')
    #part1('input.txt')

    # known_coords = {
    #     1: [11,20],
    #     2: [10,22],
    #     3: [12,20],
    # }
    # part2('example.txt', 7, known_coords)

    known_coords = {
        1: [47,30],
        2: [29,59],
        3: [56,35],
        2026: [None, None]
    }
    part2('input.txt', 2026, known_coords)