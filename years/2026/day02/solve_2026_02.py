"""
Solution for day 02 of year 2026
"""

import os
from collections import Counter

def puzzle_input():
    """Parsed input"""
    with open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8") as inputdata:
        return inputdata.read()


def get_distance(program):
    pos = "r"
    index = "roygbv"
    distance = 0
    for i in program:
        pos1 = index.index(pos)
        pos2 = index.index(i)
        if pos2 <= pos1:
            pos2 += len(index)
        distance += pos2 - pos1
        pos = i
    return distance

def get_longest_distance(program):
    counts = Counter(program)
    index = "rvbgyo"
    new_program = ""
    for i in index:
        if counts.get(i) != None:
            new_program += i * counts.get(i)
    return get_distance(new_program)


def solve(data):
    """Solve the puzzle for the given input"""
    # Part 1
    solution1 = get_distance(data)
    # Part 2
    solution2 = get_longest_distance(data)
    return solution1, solution2

if __name__ == "__main__":
    puzzle_input = puzzle_input()
    solutions = solve(puzzle_input)
    print("\n".join(str(solution) for solution in solutions))
