#!/usr/bin/env python3

import sys
sys.path.append('../General')
from utility import *

def calc_distance(program, pattern):
    distance = 0
    pos = 0
    for c in program:
        distance += pattern[pos+1:].index(c)+1
        pos = pattern.index(c)
    return distance

def main():

    program = open_data("02.data")[0]
    pattern = "roygbv"

    c = Counter(program)

    program_part_2 = "r"*c["r"]
    for p in pattern[1:][::-1]:
        program_part_2 += p * c[p]

    print(calc_distance(program, pattern + pattern))
    print(calc_distance(program_part_2, pattern + pattern))


if __name__ == "__main__":
    main()

# year 2026
# solution for 02.01: 3411
# solution for 02.02: 5623
