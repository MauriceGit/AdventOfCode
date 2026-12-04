#!/usr/bin/env python3

import sys
sys.path.append('../General')
from utility import *


def square_count(grid, pos, row, part1):
    if part1:
        square_candidates = [(x, pos[1]) for x in row]
    else:
        square_candidates = list(filter(lambda p: p[0] > pos[0] and p[1] >= pos[1], grid.keys()))

    count = 0
    for candidate in square_candidates:
        diff = sub(candidate, pos)
        p3 = add(candidate, rotate(diff, left=True))
        p4 = add(p3, rotate(rotate(diff, left=True), left=True))
        count += p3 in grid and p4 in grid

    return count


def main():

    lines = open_data("03.data")

    grid = dict()
    # x-indices of trees in one column per row
    tree_rows = []
    for y, row in enumerate(lines):
        tree_rows.append([])
        for x, c in enumerate(row):
            if c == "#":
                grid[(x,y)] = c
                tree_rows[-1].append(x)

    part1 = 0
    part2 = 0
    for y, row in enumerate(tree_rows):
        for i, x in enumerate(row):
            part1 += square_count(grid, (x,y), row[i+1:], True)
            part2 += square_count(grid, (x,y), row, False)

    print(part1)
    print(part2)


if __name__ == "__main__":
    main()

# year 2026
# solution for 03.01: 288
# solution for 03.02: 1164
