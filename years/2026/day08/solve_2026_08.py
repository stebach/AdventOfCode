"""
Solution for day 08 of year 2026
"""

import os

def puzzle_input():
    """Parsed input"""
    with open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8") as inputdata:
        return parse_lines(inputdata.readlines())

def parse_lines(lines):
    result = [None, None, None]
    for line in lines:
        parts = line.strip().split(': ')
        if parts[0] == 'Seed':
            result[0] = parts[1]
        elif parts[0] == 'Password start':
            result[1] = int(parts[1])
        elif parts[0] == 'Password length':
            result[2] = int(parts[1])
    return tuple(result)

def get_password(data, add_to_start = 0):
    start = data[1] + add_to_start
    return ''.join([char_at(data[0],i) for i in range(start - 1, start - 1 + data[2])])

def char_at(initial_string, pos):
    initial_length = len(initial_string)
    while pos >= initial_length:
        pos_without_inital = pos - initial_length

        block = 1
        while block * (block + 1) // 2 <= pos_without_inital:
            block = block + 1
        block = block - 1
        block_start = block * (block + 1) // 2

        pos_in_block = pos_without_inital - block_start
        pos = 2 * block - pos_in_block
    return initial_string[pos]

def solve(data):
    """Solve the puzzle for the given input"""
    # Part 1
    solution1 = get_password(data)

    # Part 2
    solution2 = get_password(data, 100000000000000)

    return solution1, solution2

if __name__ == "__main__":
    puzzle_input = puzzle_input()
    solutions = solve(puzzle_input)
    print("\n".join(str(solution) for solution in solutions))

