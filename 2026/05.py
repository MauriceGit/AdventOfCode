#!/usr/bin/env python3

import sys
sys.path.append('../General')
from utility import *


def overkill(buttons):

    def get_neighbors(state, display):
        return [b(display) for b in buttons if len(b(display)) <= 4]

    part_1 = set()
    part_2 = set()
    def visit(state, pos, dist, path):
        if dist <= 3:
            part_1.add(int(pos))
        part_2.add(int(pos))
        return True

    dijkstra("0", get_neighbors, visit=visit)

    return sum(part_1), sum(part_2)


def main():

    lines = lmap(lambda x: x[1:-1], open_data("05.data")[0].split(" "))

    buttons = []
    for line in lines:
        if re.match(r"^([0-9])$", line):
            buttons.append(lambda a, line=line: a + line if a != "0" else line)
        if re.match(r"^\*[0-9]$", line):
            buttons.append(lambda a, line=line: str(int(a) * int(line[1])))
        if re.match(r"^/[0-9]$", line):
            buttons.append(lambda a, line=line: str(int(a) // int(line[1])))
        if re.match(r"^([0-9])->([0-9])$", line):
            buttons.append(lambda a, line=line: a.replace(line[0], line[3]))
        if line == "oct":
            buttons.append(lambda a: oct(int(a))[2:])
        if line == "bksp":
            buttons.append(lambda a: a[:-1] if len(a) > 1 else "0")

    part_1, part_2 = overkill(buttons)
    print(part_1)
    print(part_2)


if __name__ == "__main__":
    main()

# year 2026
# solution for 05.01: 23815
# solution for 05.02: 38437889
