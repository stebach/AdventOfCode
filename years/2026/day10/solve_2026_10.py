"""
Solution for day 10 of year 2026
"""

import os
import networkx as nx
import heapq
import math

directions = ((0,-1), (1,0), (0,1), (-1,0))

def puzzle_input():
    """Parsed input"""
    with open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8") as inputdata:
        return parse_lines(inputdata.readlines())

def parse_lines(lines):
    result = []
    labyrinth = {
        'robots': [],
        'crystals': set(),
        'shelters': set(),
    }
    row = 0
    for line in lines:
        line = line.strip()
        if len(line) == 0:
            labyrinth['robots'] = tuple(labyrinth['robots'])
            result.append(labyrinth)
            labyrinth = {
                'robots': [],
                'crystals': set(),
                'shelters': set(),
            }
            row = 0
        else:
            for x, char in enumerate(line):
                if char == '#':
                    labyrinth['crystals'].add((x, row))
                elif char == '@':
                    labyrinth['robots'].append((x, row))
                elif char == 'S':
                    labyrinth['shelters'].add((x, row))
                else:
                    if char != '.':
                        print("UNKNOWN CHAR: ", char)
                        exit()
            row = row + 1
    if len(labyrinth['robots']):
        labyrinth['robots'] = tuple(labyrinth['robots'])
        result.append(labyrinth)

    return tuple(result)

def find_shortest(data):
    result = 0

    for robot in data['robots']:
        graph = nx.Graph()
        to_check = [robot]
        seen = set()
        seen.add(robot)
        shelter = None
        while len(to_check) > 0:
            check = to_check.pop()
            for direction in directions:
                pos = (direction[0] + check[0], direction[1] + check[1])
                if pos not in data['crystals']:
                    graph.add_edge(check, pos)
                    if pos not in seen:
                        to_check.append(pos)
                        seen.add(pos)
                if pos in data['shelters']:
                    shelter = pos

        shortest = nx.shortest_path_length(graph, robot, shelter)

        result = result + shortest
    return result

def find_shortest_broadcast(data):
    robots = data['robots']
    graphs = []
    shelters = []
    distances = []
    for robot in robots:
        graph = nx.Graph()
        to_check = [robot]
        seen = set()
        seen.add(robot)
        shelter = None
        while len(to_check) > 0:
            check = to_check.pop()
            for direction in directions:
                pos = (direction[0] + check[0], direction[1] + check[1])
                if pos not in data['crystals']:
                    graph.add_edge(check, pos)
                    if pos not in seen:
                        to_check.append(pos)
                        seen.add(pos)
                if pos in data['shelters']:
                    shelter = pos
        shelters.append(shelter)
        graphs.append(graph)
        distances.append(nx.shortest_path_length(graph, shelter))


    queue = [(max([distances[i][pos] for i, pos in enumerate(robots)]), 0, robots)]
    best = {
        robots: 0
    }
    while len(queue) > 0:
        max_distnace, steps, current_robots = heapq.heappop(queue)
        if steps > best[current_robots]:
            continue
        if max([distances[i][pos] for i, pos in enumerate(current_robots)]) == 0:
            return steps
        for direction in directions:
            drobots = []
            for robot in current_robots:
                pos = (robot[0] + direction[0], robot[1] + direction[1])
                if pos in data['crystals']:
                    drobots.append(robot)
                else:
                    drobots.append(pos)
            drobots = tuple(drobots)
            if steps + 1 < best.get(drobots, 10000000000):
                best[drobots] = steps + 1
                heapq.heappush(queue, (steps + 1 + max([distances[i][pos] for i, pos in enumerate(current_robots)]), steps + 1, drobots ))


def solve(data):
    """Solve the puzzle for the given input"""
    # Part 1
    solution1 = math.prod([find_shortest(x) for x in data])

    # Part 2
    solution2 = math.prod([find_shortest_broadcast(x) for x in data])

    return solution1, solution2

if __name__ == "__main__":
    puzzle_input = puzzle_input()
    solutions = solve(puzzle_input)
    print("\n".join(str(solution) for solution in solutions))

