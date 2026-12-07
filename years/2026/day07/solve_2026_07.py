"""
Solution for day 07 of year 2026
"""

import os
import z3


TYPE_AT = 0
TYPE_FROM = 1
TYPE_BETWEEN = 2


def puzzle_input():
    """Parsed input"""
    with open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8") as inputdata:
        return parse_lines(inputdata.readlines())

def parse_line(line):
    line = line.strip()
    var, line = line.split(' ', 1)
    if ' at ' in line:
        parts = line.split(' at ')[1].strip().split(',')
        return [var, (TYPE_AT, int(parts[0]), int(parts[1]))]
    elif ' from ' in line:
        parts = line[3:].split(' from ')
        numbers = [int(x) for x in parts[0].split(',')]
        return [var, (TYPE_FROM, parts[1], numbers[0], numbers[1])]
    elif ' between ' in line:
        parts = line.split(' between ')[1].split(' and ')
        return [var, (TYPE_BETWEEN, parts[0], parts[1])]
    return line

def parse_lines(lines):
    result = {}
    for line in lines:
        item = parse_line(line)
        if item[0] not in result:
            result[item[0]] = []
        result[item[0]].append(item[1])
    return result

def find(data, key):
    coords = {}
    keys = list(data.keys())
    for key2 in keys:
        for line in data[key2]:
            if line[0] == TYPE_FROM:
                inverse = (TYPE_FROM, key2, -line[2], -line[3])
                if line[1] not in data:
                    data[line[1]] = []
                if inverse not in data[line[1]]:
                    data[line[1]].append(inverse)
    return get_coords(key, coords, data)

def get_coords(key, coords, data, seen=None):
    if seen is None:
        seen= set()
    if key in coords:
        return coords[key]
    if key in seen or key not in data:
        return None
    seen.add(key)

    result = None
    for line in data[key]:
        if line[0] == TYPE_AT:
            result = (line[1], line[2])
        elif line[0] == TYPE_FROM:
            origin = get_coords(line[1], coords, data, seen)
            if origin is not None:
                result = (origin[0] + line[2], origin[1] + line[3])
        elif line[0] == TYPE_BETWEEN:
            c1 = get_coords(line[1], coords, data, seen)
            c2 = get_coords(line[2], coords, data, seen)
            if c1 is not None and c2 is not None:
                result = ((c1[0] + c2[0]) // 2, (c1[1] + c2[1]) // 2)
        if result is not None:
            break
    seen.discard(key)
    if result is not None:
        coords[key] = result
    return result

def point(name, points):
    if name not in points:
        points[name] = (z3.Real(name + '_x'), z3.Real(name + '_y'))
    return points[name]

def build_solver(data):
    import z3
    points = {}

    solver = z3.Solver()
    for key in data:
        x, y = point(key, points)
        for line in data[key]:
            if line[0] == TYPE_AT:
                solver.add(x == line[1], y == line[2])
            elif line[0] == TYPE_FROM:
                originx, originy = point(line[1], points)
                solver.add(x == originx + line[2], y == originy + line[3])
            elif line[0] == TYPE_BETWEEN:
                ax, ay = point(line[1], points)
                bx, by = point(line[2], points)
                solver.add(2 * x == ax + bx)
                solver.add(2 * y == ay + by)

    return solver, points


def find_z3(data, key):
    solver, points = build_solver(data)
    if solver.check() != z3.sat:
        print('err')
        return None
    x, y = points[key]
    model = solver.model()
    result = tuple(int(model.eval(v).as_fraction()) for v in (x, y))

    solver.add(z3.Or(x != result[0], y != result[1]))
    if solver.check() == z3.sat:
        other = solver.model()
        print('multiple solutions found:', key)
        print(result)
        print((other.eval(x).as_fraction(), other.eval(y).as_fraction()))
        return None
    return result


def solve(data):
    """Solve the puzzle for the given input"""
    solution1 = find_z3(data, 'SHOVEL')

    solution2 = find_z3(data, 'X')
    return solution1, solution2

if __name__ == "__main__":
    puzzle_input = puzzle_input()
    solutions = solve(puzzle_input)
    print("\n".join(str(solution) for solution in solutions))
