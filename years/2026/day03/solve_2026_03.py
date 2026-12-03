"""
Solution for day 03 of year 2026
"""

import os
import time

def puzzle_input():
    """Parsed input"""
    with open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8") as inputdata:
        return parse_lines(inputdata.readlines())

def parse_lines(lines):
    trees = []
    for i in range(len(lines)):
        for j in range(len(lines[i])):
            if lines[i][j] == '#':
                trees.append((j, i))
    return tuple([tuple(trees), len(lines), len(lines[0])])

def count_squares(trees):
    squares = 0
    tree_set = set(trees[0])
    for i in tree_set:
        for x in range(i[0] + 1, trees[2]):
            dist =  x - i[0]
            if (i[0] + dist, i[1]) in tree_set and (i[0], i[1] + dist) in tree_set and (i[0] + dist, i[1] + dist) in trees[0]:
                squares += 1
    return squares

def count_squares_rotated(trees):
    squares = 0
    tree_set = set(trees[0])
    for i in tree_set:
        for x in range(i[0] + 1, trees[2]):
            for y in range (i[1], trees[1]):
                dist_x =  x - i[0]
                dist_y =  y - i[1]
                if (i[0] + dist_x, i[1] + dist_y) in tree_set and (i[0] - dist_y, i[1] + dist_x) in tree_set and (i[0] + dist_x - dist_y, i[1] + dist_y + dist_x) in tree_set:
                    squares += 1
    return squares

def solve(data):
    """Solve the puzzle for the given input"""
    # Part 1
    solution1 = count_squares(data)

    # Part 2
    solution2 = count_squares_rotated(data)
    return solution1, solution2

if __name__ == "__main__":
    puzzle_input = puzzle_input()

    print(count_squares(puzzle_input))

    print(count_squares_rotated(puzzle_input))
