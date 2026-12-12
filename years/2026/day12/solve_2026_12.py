"""
Solution for day 12 of year 2026
"""

import os
import networkx as nx
import itertools
    #import matplotlib.pyplot as plt

def puzzle_input():
    """Parsed input"""
    with open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8") as inputdata:
        return parse_lines(inputdata.readlines())

def parse_lines(lines):
    result = {}
    roomname = None
    for line in lines:
        line = line.strip()
        if line.startswith('Room '):
            if roomname != None:
                result[roomname] = parseRoom(room, grid)
            roomname = line[6:-2]
            readmode = ""
            room = []
            grid = []
        elif len(line) == 0:
            if readmode == "":
                readmode = "recursive"
            else:
                readmode = "mundane"
        else:
            if readmode == "recursive":
                room.append(line)
            else:
                grid.append(line)

    result[roomname] = parseRoom(room, grid)
    
    return result

def parseRoom(room, grid):
    result = [
        tuple(room),
        {
        }
    ]
    graph = nx.Graph()
    for y, line in enumerate(grid):
        for x, char in enumerate(line):
            if char == '.':
                graph.add_node((x,y))
                if x > 0 and grid[y][x-1] == '.':
                    graph.add_edge((x,y),(x-1,y))
                if y > 0 and grid[y-1][x] == '.':
                    graph.add_edge((x,y),(x,y-1))

    end = len(grid) - 1
    center = end // 2
    doors = {
        'n': (center, 0),
        'e': (end, center),
        's': (center, end),
        'w': (0, center)
    }

    for pair in itertools.combinations('nesw', 2):
        if nx.has_path(graph, doors[pair[0]], doors[pair[1]]):
            result[1][tuple(sorted((pair[0],pair[1])))] = nx.shortest_path_length(graph, doors[pair[0]], doors[pair[1]]) + 1
        else:
            result[1][tuple(sorted((pair[0],pair[1])))] = float('inf')

    for pair in itertools.combinations('neswlr', 2):
        if 'l' in pair or 'r' in pair:
            newkey = tuple(sorted([pair[0].replace('l','w').replace('r','e'), pair[1].replace('l','w').replace('r','e')]))
            if newkey[0] != newkey[1]:
                result[1][tuple(sorted([pair[0], pair[1]]))] = result[1][newkey]
            else:
                result[1][tuple(sorted([pair[0], pair[1]]))] = float('inf')

    return tuple(result)

def expand(data, amount=9):
    return get_expanded(data, 'T', amount)[1][('l', 'r')] - 1


def get_expanded(data, room_type, level):
    key = room_type + str(level)
    if (level == 0):
        return data[room_type]
    if key in data:
        return data[key]

    grid = data[room_type][0]
    end = len(grid) - 1
    center = end // 2

    rooms = {}
    for y, line in enumerate(grid):
        for x, subroom in enumerate(line):
            rooms[x,y] = get_expanded(data, subroom, level - 1)

    outer = {
        'n': samedoor(center, 0, 'n'),
        'e': samedoor(end, center, 'e'),
        's': samedoor(center, end, 's'),
        'w': samedoor(0, center, 'w'),
        'l': 'l',
        'r': 'r',
    }
    graph = nx.Graph()
    for node in outer.values():
        graph.add_node(node)

    for (x, y), child in rooms.items():
        for (a, b), cost in child[1].items():
            if cost == float('inf') or (a, b) == ('l', 'r'):
                continue
            if 'l' in (a, b):
                if x == 0:
                    other = b if a == 'l' else a
                    add_to_graph(graph, 'l', samedoor(x, y, other), cost)
            elif 'r' in (a, b):
                if x == end:
                    other = b if a == 'r' else a
                    add_to_graph(graph, samedoor(x, y, other), 'r', cost)
            else:
                add_to_graph(graph, samedoor(x, y, a), samedoor(x, y, b), cost)
    
    result = {}
    for a, source in outer.items():
        dist = nx.single_source_dijkstra_path_length(graph, source, weight='weight')
        for b, target in outer.items():
            if a != b:
                result[tuple(sorted((a, b)))] = dist.get(target, float('inf'))

    data[key] = (grid, result)

    return data[key]

def add_to_graph(graph, u, v, cost):
        if graph.has_edge(u, v) and graph[u][v]['weight'] <= cost:
            return
        graph.add_edge(u, v, weight=cost)

def samedoor(x, y, direction):
    if direction in ('n', 'w'):
        return (x, y, direction)
    if direction == 'e':
        return (x + 1, y, 'w')
    return (x, y + 1, 'n')

def solve(data):
    """Solve the puzzle for the given input"""
    # Part 1
    solution1 = expand(data)

    return solution1, 1

if __name__ == "__main__":
    puzzle_input = puzzle_input()
    solutions = solve(puzzle_input)
    print("\n".join(str(solution) for solution in solutions))

