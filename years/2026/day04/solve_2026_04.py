"""
Solution for day 04 of year 2026
"""

import os

def puzzle_input():
    """Parsed input"""
    with open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8") as inputdata:
        return tuple(map(lambda line: line.strip(), inputdata.readlines()))

def min_instructions(line):
    instructions = []
    for pos in range(len(line)):
        instructions.append(line[pos])
        if test_instructions(line, instructions):
            break
    return len(instructions)

def test_instructions(line, instructions):
    local_instructions = instructions.copy()
    for pos in range(len(line)):
        c = local_instructions[pos % len(local_instructions)]
        if c == '?':
            c = line[pos]
            local_instructions[pos % len(local_instructions)] = c
        if c != line[pos] and '?' != line[pos]:
            return False
    return True

def solve(data):
    """Solve the puzzle for the given input"""
    # Part 1
    solution1 = 0
    for line in data:
        solution1 += min_instructions(line)

    # Part 2
    solution2 = min_instructions("".join(data))
    return solution1, solution2

if __name__ == "__main__":
    puzzle_input = puzzle_input()
    solutions = solve(puzzle_input)
    print("\n".join(str(solution) for solution in solutions))

