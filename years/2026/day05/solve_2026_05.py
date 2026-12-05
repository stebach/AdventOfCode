"""
Solution for day 05 of year 2026
"""

import os
from itertools import product
from collections import deque

TYPE_APPEND = 0
TYPE_MULTIPLY = 1
TYPE_DIVIDE = 2
TYPE_REPLACE = 3
TYPE_OCTAL = 4
TYPE_BACKSPACE = 5
TYPE_NOTHING = 6

def puzzle_input():
    """Parsed input"""
    with open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8") as inputdata:
        # as one big text
        # return inputdata.read()

        # as tuple (int)
        # return tuple(map(lambda line: int(line.strip()), inputdata.readlines()))

        # as tuple (strings)
        # return tuple(map(lambda line: line.strip(), inputdata.readlines()))

        # run lines through function
        return parse_lines(inputdata.readlines())

def parse_lines(lines):
    buttons = [x[1:-1] for x in lines[0].strip().split(' ')]
    return parse_buttons(buttons)

def parse_buttons(data):
    buttons = []
    for line in data:
        if line == 'oct':
            buttons.append((TYPE_OCTAL,))
        elif line == 'bksp':
            buttons.append((TYPE_BACKSPACE,))
        elif line.startswith('*'):
            buttons.append((TYPE_MULTIPLY, int(line[1:])))
        elif line.startswith('/'):
            buttons.append((TYPE_DIVIDE, int(line[1:])))
        elif '->' in line:
            parts = line.split('->')
            buttons.append((TYPE_REPLACE, parts[0], parts[1]))
        else:
            buttons.append((TYPE_APPEND, int(line)))

    return tuple(buttons)

def press_button(button, current_value):
    value = current_value

    if button[0] == TYPE_APPEND:
        value = value * 10 + button[1]
    elif button[0] == TYPE_MULTIPLY:
        value = value * button[1]
    elif button[0] == TYPE_DIVIDE:
        value = value // button[1]
    elif button[0] == TYPE_REPLACE:
        value = int(str(value).replace(button[1], button[2]))
    elif button[0] == TYPE_OCTAL:
        value = int(oct(value)[2:])
    elif button[0] == TYPE_BACKSPACE:
        value = value // 10

    return value

def get_combinations(buttons, max_buttons):
    with_nobutton = buttons + ((TYPE_NOTHING,),)

    combinations = product(with_nobutton, repeat=max_buttons)

    results = set()
    for combination in combinations:
        results.add(press_button(combination[2], press_button(combination[1], press_button(combination[0], 0))))

    return sum(results)

def try_all_numbers(buttons):
    seen = set()
    seen.add(0)

    numbers = deque()
    numbers.append(0)

    while len(numbers) > 0:
        number = numbers.popleft()
        for button in buttons:
            new_number = press_button(button, number)
            if new_number not in seen and new_number < 10000:
                seen.add(new_number)
                numbers.append(new_number)


    return sum(seen)

def try_buttons(buttons, value, seen):
    for button in buttons:
        new_value = press_button(button, value)
        if new_value not in seen and new_value < 10000:
            print(new_value)
            seen.add(new_value)
            try_buttons(buttons, new_value, seen)

def solve(data):
    """Solve the puzzle for the given input"""
    # Part 1
    solution1 = get_combinations(data, 3)

    # Part 2
    solution2 = try_all_numbers(data)

    return solution1, solution2

if __name__ == "__main__":
    puzzle_input = puzzle_input()
    solutions = solve(puzzle_input)
    print("\n".join(str(solution) for solution in solutions))
