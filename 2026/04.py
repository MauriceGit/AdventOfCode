#!/usr/bin/env python3

import sys
sys.path.append('../General')
from utility import *


def validate_pattern(pattern, code):

    for i in range(len(code)):
        a = pattern[i%len(pattern)]
        b = code[i]
        if a != b and a != '?' and b != '?':
            return False
        if a != b and a == '?':
            pattern[i%len(pattern)] = b
    return True


def calc_length(code):
    for i in range(1, len(code)+1):
        if validate_pattern(code[:i], code):
            return i


def main():

    barcodes = open_data("04.data")

    print(sum(calc_length(list(code)) for code in barcodes))
    print(calc_length(list("".join(barcodes))))


if __name__ == "__main__":
    main()

# year 2026
# solution for 04.01: 7893
# solution for 04.02: 1995
