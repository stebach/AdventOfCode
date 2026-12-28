"""
Solution for day 04 of year 2015
"""

import os
from hashlib import md5
from multiprocessing import Pool

CHUNK = 15
SUFFIXES = [b'%03d' % i for i in range(1000)]

def puzzle_input():
    """Parsed input"""
    with open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8") as inputdata:
        return tuple(map(lambda line: line.strip(), inputdata.readlines()))

def find_in_blocks(key, limit, start, end):
    for block in range(start, end):
        prefix = key + b'%d' % block
        for suffix in SUFFIXES:
            if md5(prefix + suffix).digest() < limit:
                return block*1000 + int(suffix)

def search_chunk(chunk):
    key, start, end, limit = chunk
    return find_in_blocks(key, limit, start, end)

def find_parallel(data, start = 0, six_zeroes = False):
    key = data.encode()
    limit = b'\x00\x00\x10'
    if six_zeroes:
        limit = b'\x00\x00\x01'
    chunks = ((key, x, x + CHUNK, limit) for x in range(start, 5_000, CHUNK))
    with Pool() as pool:
        for result in pool.imap(search_chunk, chunks):
            if result != None:
                return result

def solve(data):
    """Solve the puzzle for the given input"""
    # Part 1
    solution1 = find_parallel(data[0])

    # Part 2
    solution2 = find_parallel(data[0], solution1 // 1000, True)

    return solution1, solution2

if __name__ == "__main__":
    puzzle_input = puzzle_input()
    solutions = solve(puzzle_input)
    print("\n".join(str(solution) for solution in solutions))

