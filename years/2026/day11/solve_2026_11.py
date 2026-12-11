"""
Solution for day 11 of year 2026
"""

import os

def puzzle_input():
    """Parsed input"""
    with open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8") as inputdata:
        return tuple(map(parse_line, inputdata.readlines()))

def parse_line(line):
    line = line.strip()[6:].split(' ')
    result = []
    if line[0] == 'acc':
        result.append(line[1])
        result.append(int(line[2]))
    else:
        result.append(line[1])
        result.append(int(line[0]))

    if len(line) > 3:
        result.append(line[5])
        result.append(int(line[6]))
    return tuple(result)

def run(data, input):
    val = input
    for instruction in data:
        if len(instruction) > 2 and ((instruction[2] == '>' and val <= instruction[3]) or (instruction[2] == '<' and val >= instruction[3])):
            continue
        if instruction[0] == '+':
            val = instruction[1] + val
        elif instruction[0] == '-':
            val = instruction[1] - val
    return val

def find_inputs_for(data, result):
    values = [(result, result)]
    for i in range(len(data)-1,-1,-1):
        next_values = []
        instruction = data[i]
        if len(instruction) > 2:
            if instruction[0] == '+':
                for val in values:
                    low = val[0] - instruction[1]
                    high = val[1] - instruction[1]
                    if instruction[2] == '<':
                        check = (low, min(high, instruction[3] - 1))
                        skipped = (max(val[0], instruction[3]), val[1])
                    elif instruction[2] == '>':
                        check = (max(low, instruction[3] + 1), high)
                        skipped = (val[0], min(val[1], instruction[3]))
                    if check[0] <= check[1]:
                        next_values.append(check)
                    if skipped[0] <= skipped[1]:
                        next_values.append(skipped)
            elif instruction[0] == '-':
                for val in values:
                    low = instruction[1] - val[1]
                    high = instruction[1] - val[0]
                    if instruction[2] == '<':
                        check = (low, min(high, instruction[3] - 1))
                        skipped = (max(val[0], instruction[3]), val[1])
                    elif instruction[2] == '>':
                        check = (max(low, instruction[3] + 1), high)
                        skipped = (val[0], min(val[1], instruction[3]))
                    if check[0] <= check[1]:
                        next_values.append(check)
                    if skipped[0] <= skipped[1]:
                        next_values.append(skipped)
        else:
            if instruction[0] == '+':
                for val in values:
                    next_values.append((val[0] - instruction[1], val[1] - instruction[1]))
            elif instruction[0] == '-':
                for val in values:
                    next_values.append((instruction[1] - val[1],instruction[1] - val[0]))
        next_values = sorted(next_values)
        values = []
        values.append(next_values[0])
        for val in next_values[1::]:
            if values[-1][1] + 1 >= val[0]:
                values[-1] = (values[-1][0], max(values[-1][1], val[1]))
            else:
                values.append(val)
    return sum([x[1] - x[0] + 1 for x in values])

def solve(data):
    """Solve the puzzle for the given input"""
    # Part 1
    solution1 = run(data, 2026)

    # Part 2
    solution2 = find_inputs_for(data, 2026)
    print(data)
    print(solution2)
    exit()
    return solution1, solution2

if __name__ == "__main__":
    puzzle_input = puzzle_input()
    solutions = solve(puzzle_input)
    print("\n".join(str(solution) for solution in solutions))

def tools():
    print('map example:')
    #import networkx as nx
    #import matplotlib.pyplot as plt
    #graph = nx.Graph()
    #graph = nx.DiGraph() #directional graph
    #graph.add_edge((0,0),(0,1))
    #graph.add_edge((0,1),(1,1))
    #graph.add_edge((1,0),(1,1))
    #nx.shortest_path(graph, (0,0), (1,0))
    #nx.draw(graph, pos={x:x for x in graph.nodes}, with_labels=True)
    #graph.add_edge(1, 2, weight=3)
    #graph.add_edge(1, 3, weight=7, capacity=15, length=342.7)
    #nx.dijkstra_path(graph, (0,0), (1,0))
    #nx.dijkstra_path(graph, (0,0), (1, 0), calc_path_weight)
    #def calc_path_weight(from_node, to_node, edge_attributes):
    #   return xxx
    #plt.show()

    print('numpy:')
    #import numpy as np
    #np.lcm(1,2)
    #np.lcm.reduce([1,2,3,4])

    print('z3:')
    #import z3
    #opt = z3.Solver()
    #a = z3.Int('a')
    #b = z3.Int('b')
    #c = z3.Int('c')
    #opt.add(a < 6, a > 0, b < 6, b > 0, c < 6, c > 0)
    #if opt.check() == z3.unsat:
    #    model = opt.model()
    #    print(model)
    #    print(model[a])
    #    print(model[b])
    #    print(model[c])
    #opt = z3.Optimize()
    #x = z3.Int('x')
    #y = z3.Int('y')
    #z = z3.Int('z')
    #count = z3.Int('count')
    #opt.maximize(count)
    #if opt.check() == z3.sat:
    #    model = opt.model()

    print('cache')
    # from functools import lru_cache 

    print('regex')
    # import regex
    # pattern = r'([0-9]|one|two|three|four|five|six|seven|eight|nine)'
    # result = regex.findall(pattern, data, overlapped=True)
    # for match in regex.finditer(r'mul\((\d+),(\d+)\)|do(n\'t)?\(\)', data):
    #    if match.group(0) in ('do()', 'don\'t()'):
