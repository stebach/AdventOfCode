"""
Solution for day 09 of year 2026
"""

import os
import time

DIRECTION_UP = (0, -1)
DIRECTION_DOWN = (0, 1)
DIRECTION_LEFT = (-1, 0)
DIRECTION_RIGHT = (1, 0)
orthagonal = (DIRECTION_UP, DIRECTION_RIGHT, DIRECTION_DOWN, DIRECTION_LEFT)

def puzzle_input():
    """Parsed input"""
    with open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8") as inputdata:
        return parse_lines(inputdata.readlines())


def parse_lines(lines):
    result = {}
    for y, line in enumerate(lines):
        line = line.strip()
        for x, char in enumerate(line):
            result[(x, y)] = char

    return result

def deduct_shapes(data, complete_one_loop = False):
    changed = True
    rows = max([y[1] for y in data.keys()]) + 1
    cols = max([x[0] for x in data.keys()]) + 1
    while changed:
        changed = False
        for y in range(rows):
            for x in range(cols):
                if data[(x,y)] == '.':
                    possible_connection = []
                    required_connection = []

                    for z, direction in enumerate(orthagonal):
                        pos = (x + direction[0], y + direction[1])
                        if pos[0] >= cols or pos[0] < 0 or pos[1] >= rows or pos[1] < 0:
                            continue
                        if data[pos] == '.':
                            possible_connection.append(direction)
                        elif data[pos] == '|':
                            if direction in (DIRECTION_DOWN, DIRECTION_UP):
                                required_connection.append(direction)
                        elif data[pos] == '-':
                            if direction in (DIRECTION_LEFT, DIRECTION_RIGHT):
                                required_connection.append(direction)
                        elif data[pos] == 'F':
                            if direction in (DIRECTION_LEFT, DIRECTION_UP):
                                required_connection.append(direction)
                        elif data[pos] == '7':
                            if direction in (DIRECTION_RIGHT, DIRECTION_UP):
                                required_connection.append(direction)
                        elif data[pos] == 'J':
                            if direction in (DIRECTION_RIGHT, DIRECTION_DOWN):
                                required_connection.append(direction)
                        elif data[pos] == 'L':
                            if direction in (DIRECTION_LEFT, DIRECTION_DOWN):
                                required_connection.append(direction)

                    if len(required_connection) == 2:
                        data[(x,y)] = get_connection(required_connection)
                        changed = True
                    elif len(possible_connection + required_connection) == 2:
                        data[(x,y)] = get_connection(possible_connection + required_connection)
                        changed = True

    if complete_one_loop:
        data_with_connections = {}
        for y in range(rows):
            for x in range(cols):
                data_with_connections[(x*2, y*2)] = data[(x,y)]
                for direction in orthagonal:
                    if (x*2 + direction[0], y*2 + direction[1]) not in data_with_connections:
                        data_with_connections[(x*2 + direction[0], y*2 + direction[1])] = -1
                
                if x == 0:
                    data_with_connections[(x*2-1, y*2)] = 0
                if x + 1 == cols:
                    data_with_connections[(x*2+1, y*2)] = 0
                if y == 0:
                    data_with_connections[(x*2, y*2-1)] = 0
                if y + 1 == rows:
                    data_with_connections[(x*2, y*2+1)] = 0

                if data[(x,y)] == '-':
                    data_with_connections[(x*2+1, y*2)] = 1
                    data_with_connections[(x*2-1, y*2)] = 1
                    data_with_connections[(x*2, y*2+1)] = 0
                    data_with_connections[(x*2, y*2-1)] = 0
                elif data[(x,y)] == '|':
                    data_with_connections[(x*2, y*2+1)] = 1
                    data_with_connections[(x*2, y*2-1)] = 1
                    data_with_connections[(x*2+1, y*2)] = 0
                    data_with_connections[(x*2-1, y*2)] = 0
                elif data[(x,y)] == 'L':
                    data_with_connections[(x*2+1, y*2)] = 1
                    data_with_connections[(x*2, y*2-1)] = 1
                    data_with_connections[(x*2-1, y*2)] = 0
                    data_with_connections[(x*2, y*2+1)] = 0
                elif data[(x,y)] == 'J':
                    data_with_connections[(x*2-1, y*2)] = 1
                    data_with_connections[(x*2, y*2-1)] = 1
                    data_with_connections[(x*2+1, y*2)] = 0
                    data_with_connections[(x*2, y*2+1)] = 0
                elif data[(x,y)] == 'F':
                    data_with_connections[(x*2+1, y*2)] = 1
                    data_with_connections[(x*2, y*2+1)] = 1
                    data_with_connections[(x*2-1, y*2)] = 0
                    data_with_connections[(x*2, y*2-1)] = 0
                elif data[(x,y)] == '7':
                    data_with_connections[(x*2-1, y*2)] = 1
                    data_with_connections[(x*2, y*2+1)] = 1
                    data_with_connections[(x*2+1, y*2)] = 0
                    data_with_connections[(x*2, y*2-1)] = 0
                elif data[(x,y)] == '#':
                    data_with_connections[(x*2-1, y*2)] = 0
                    data_with_connections[(x*2, y*2+1)] = 0
                    data_with_connections[(x*2+1, y*2)] = 0
                    data_with_connections[(x*2, y*2-1)] = 0

        data_with_connections = find_one_loop(data_with_connections, rows, cols)
        for y in range(rows):
            for x in range(cols):
                data[(x,y)] = data_with_connections[(x*2, y*2)]



    return data

def find_one_loop(data, rows, cols):
    fields_required = 0
    for y in range(rows):
        for x in range(cols):
            if data[(x*2,y*2)] != '#':
                fields_required = fields_required + 1

    changed = True
    while changed:
        changed = False
        for y in range(rows):
            for x in range(cols):
                current = data[(x*2, y*2)]
                if current == '.':
                    possible_connection = []
                    required_connection = []
                    for direction in orthagonal:
                        pos = (x*2 + direction[0], y*2 + direction[1])
                        if data[pos] == 1:
                            required_connection.append(direction)
                        elif data[pos] == -1:
                            possible_connection.append(direction)
                    if len(required_connection) > 2 or len(required_connection + possible_connection) < 2:
                        return None
                    if len(required_connection) == 2:
                        for direction in orthagonal:
                            if direction not in required_connection:
                                pos = (x*2 + direction[0], y*2 + direction[1])
                                data[pos] = 0
                        data[(x*2,y*2)] = get_connection(required_connection)
                        changed = True
                    elif len(required_connection + possible_connection) == 2:
                        possible_connection = possible_connection + required_connection
                        for direction in orthagonal:
                            if direction in possible_connection:
                                pos = (x*2 + direction[0], y*2 + direction[1])
                                data[pos] = 1
                            else:
                                pos = (x*2 + direction[0], y*2 + direction[1])
                                data[pos] = 0

                        data[(x*2,y*2)] = get_connection(possible_connection)
                        changed = True
        check = loop_check(data, rows, cols, fields_required)
        if check == None:
            return None

    for y in range(rows-1):
        for x in range(cols-1):
            if data[(x*2, y*2)] == 'F' and data[(x*2, y*2 + 2)] == 'L' and data[(x*2 + 2, y*2+1)] == -1:
                data[(x*2 + 2, y*2+1)] = 0
            if data[(x*2 + 2, y*2)] == '7' and data[(x*2 + 2, y*2 + 2)] == 'J' and data[(x*2, y*2+1)] == -1:
                data[(x*2, y*2+1)] = 0
            if data[(x*2, y*2)] == 'F' and data[(x*2 + 2, y*2)] == '7' and data[(x*2+1, y*2 + 2)] == -1:
                data[(x*2+1, y*2 + 2)] = 0
            if data[(x*2, y*2 + 2)] == 'L' and data[(x*2 + 2, y*2 + 2)] == 'J' and data[(x*2+1, y*2)] == -1:
                data[(x*2+1, y*2)] = 0

    next_guess = None
    for y in range(rows-1):
        for x in range(cols-1):
            if data[(x*2+1, y*2)] == -1:
                next_guess = (x*2+1, y*2)
            elif data[(x*2, y*2+1)] == -1:
                next_guess = (x*2, y*2+1)
            if next_guess != None:
                break
        if next_guess != None:
            break

    if next_guess == None:
        visited = set()
        pos = (0,0)
        while data[pos] == '#':
            pos =  (pos[0] + 2, pos[1] + 0)

        visited.add(pos)
        while True:
            direction = None
            for possible_direction in orthagonal:
                if (pos[0] + possible_direction[0] * 2, pos[1] + possible_direction[1] * 2) not in visited and data[(pos[0] + possible_direction[0], pos[1] + possible_direction[1])] == 1:
                    direction = possible_direction
            if direction == None:
                break
            pos = (pos[0] + direction[0] * 2, pos[1] + direction[1] * 2)
            visited.add(pos)

        if len(visited) == fields_required:
            return data

        return None

    for value in (1, 0):
        guess = dict(data)
        guess[next_guess] = value
        result = find_one_loop(guess, rows, cols)
        if result != None:
            return result

    return None

def loop_check(data, rows, cols, required_fields):
    visited = set()
    visited_edges = set()
    for y in range(rows):
        for x in range(cols):
            pos = (x*2, y*2)
            if pos in visited or data[pos] == '#':
                continue
            to_check = [pos]
            visited.add(pos)

            while len(to_check) > 0:
                pos = to_check.pop()
                directions = [d for d in orthagonal if data[(pos[0] + d[0], pos[1] + d[1])] == 1 and (pos[0] + d[0], pos[1] + d[1]) not in visited_edges]
                if len(directions) == 0:
                    continue
                for direction in directions:
                    visited_edges.add((pos[0] + direction[0], pos[1] + direction[1]))
                    pos2 = (pos[0] + direction[0] * 2, pos[1] + direction[1] * 2)
                    if pos2 in visited:
                        if len(visited) != required_fields:
                            return None
                        return True
                    visited.add(pos2)
                    to_check.append(pos2)

    return False

def get_connection(directions):
    if DIRECTION_UP in directions:
        if DIRECTION_DOWN in directions:
            return '|'
        elif DIRECTION_LEFT in directions:
            return 'J'
        elif DIRECTION_RIGHT in directions:
            return 'L'
    elif DIRECTION_DOWN in directions:
        if DIRECTION_LEFT in directions:
            return '7'
        elif DIRECTION_RIGHT in directions:
            return 'F'
    return '-'

def calc_duration(data):
    base_cost = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
    }
    duration = 0
    for x in data.items():
        if x[1] not in base_cost:
            continue
        duration = duration + base_cost[x[1]] * (1 + x[0][1] + x[0][0] * 1000)
    return duration

def solve(data):
    """Solve the puzzle for the given input"""
    # Part 1
    solution1 = calc_duration(deduct_shapes(data))

    # Part 2
    solution2 = calc_duration(deduct_shapes(data, True))
    return solution1, solution2

if __name__ == "__main__":
    puzzle_input = puzzle_input()
    solutions = solve(puzzle_input)
    print("\n".join(str(solution) for solution in solutions))
