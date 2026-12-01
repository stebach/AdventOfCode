"""
Solution for day 01 of year 2026
"""

import os
from collections import Counter
from math import prod

def puzzle_input():
    """Parsed input"""
    with open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8") as inputdata:
        return tuple(map(lambda line: int(line.strip()), inputdata.readlines()))

def solve(data):
    """Solve the puzzle for the given input"""
    # Part 1
    top3 = Counter(data).most_common(3)
    solution1 = prod([x[0] for x in top3])
    # Part 2
    least3 = Counter(data).most_common()
    solution2 = prod([x[0] for x in least3[:-4:-1]])
    return solution1, solution2

if __name__ == "__main__":
    puzzle_input = puzzle_input()
    solutions = solve(puzzle_input)
    print("\n".join(str(solution) for solution in solutions))
