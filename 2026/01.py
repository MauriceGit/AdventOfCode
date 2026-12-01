#!/usr/bin/env python3

import sys
sys.path.append('../General')
from utility import *


def main():

    lines = ints(open_data("01.data"))
    ids = sorted(list(Counter(lines).items()), key=lambda x: x[1], reverse=True)
    print(reduce(operator.mul, [c[0] for c in ids[:3]]))
    print(reduce(operator.mul, [c[0] for c in ids[-3:]]))


if __name__ == "__main__":
    main()

# year 2026
# solution for 01.01: 128108430
# solution for 01.02: 511511116
