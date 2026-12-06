"""
Solution for day 06 of year 2026
"""

import os
import networkx as nx
import matplotlib.pyplot as plt

def puzzle_input():
    """Parsed input"""
    with open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8") as inputdata:
        return parse_lines(inputdata.readlines())

def parse_lines(lines):
    result = {}
    for line in lines:
        parts = line.strip().split('-')
        result[int(parts[0])] = tuple([int(x) for x in parts[1].split(',')])
    return result

def find_center(data):
    graph = nx.Graph()

    for row in data.items():
        for connection in row[1]:
            graph.add_edge(row[0], connection)

    corners = [point for point, degree in graph.degree() if degree == 2]
    center =[point for point in graph if len(nx.dijkstra_path(graph, point, corners[0])) == len(nx.dijkstra_path(graph, point, corners[1])) and len(nx.dijkstra_path(graph, point, corners[1])) == len(nx.dijkstra_path(graph, point, corners[2]))]

    return center[0]

def find_coordinate(data, coords, point2find):
    graph = nx.Graph()

    for row in data.items():
        for connection in row[1]:
            graph.add_edge(row[0], connection)


    keys = list(coords.keys())
    connection_dist = len(nx.dijkstra_path(graph, keys[0], keys[1])) - 1;
    real_dist = abs(coords[keys[0]][0] - coords[keys[1]][0]) + abs(coords[keys[0]][1] - coords[keys[1]][1])
    factor = real_dist // connection_dist

    distances = {}
    for point in coords.items():
        distances[point[0]] = (len(nx.dijkstra_path(graph, point[0], point2find)) - 1) * factor

    candidates = find_candidates(coords, distances)

    corners = [point for point, degree in graph.degree() if degree == 2]
    corner_candidates = [None, None, None, None]
    current_corner = 0

    while len(candidates) > 1:
        for point in coords.items():
            distances[point[0]] = (len(nx.dijkstra_path(graph, point[0], corners[current_corner])) - 1) * factor
        corner_candidates[current_corner] = find_candidates(coords, distances)
        current_corner += 1
        for point in coords.items():
            distances[point[0]] = (len(nx.dijkstra_path(graph, point[0], corners[current_corner])) - 1) * factor
        corner_candidates[current_corner] = find_candidates(coords, distances)
        current_corner += 1
        for point in coords.items():
            distances[point[0]] = (len(nx.dijkstra_path(graph, point[0], corners[current_corner])) - 1) * factor
        corner_candidates[current_corner] = find_candidates(coords, distances)
        current_corner += 1
        for point in coords.items():
            distances[point[0]] = (len(nx.dijkstra_path(graph, point[0], corners[current_corner])) - 1) * factor
        corner_candidates[current_corner] = find_candidates(coords, distances)

        length_to_corner0 = {
            1: None,
            2: None,
            3: None,
        }
        for corner in range(1,3):
            length_to_corner0[corner] = (len(nx.dijkstra_path(graph, corners[0], corners[corner])) - 1) * factor

        side_length = min([length_to_corner0[1],length_to_corner0[2]])
        if length_to_corner0[1] == length_to_corner0[2]:
            length_to_corner0[3] = length_to_corner0[1] * 2
        else:
            length_to_corner0[3] = side_length


        max_loops = 1000
        while len(corner_candidates[0]) > 1 and len(corner_candidates[1]) > 1 and len(corner_candidates[2]) > 1 and len(corner_candidates[3]) > 1 and max_loops > 0:
            max_loops = max_loops -1

            for corner in range(1,4):
                if length_to_corner0[corner] == side_length:
                    corner_candidates[0] = find_octagonals(corner_candidates[0], corner_candidates[corner], side_length)
                    corner_candidates[corner] = find_octagonals(corner_candidates[corner], corner_candidates[0], side_length)
                else:
                    corner_candidates[0] = find_diagonals(corner_candidates[0], corner_candidates[corner], side_length)
                    corner_candidates[corner] = find_diagonals(corner_candidates[corner], corner_candidates[0], side_length)

        corner_to_use = []
        for corner in range(0,4):
            if len(corner_candidates[corner]) == 1:
                corner_to_use = corner

        distances = {}
        for point in coords.items():
            distances[point[0]] = (len(nx.dijkstra_path(graph, point[0], point2find)) - 1) * factor

        candidates2 = find_candidates({1: coords[1], 2: coords[2], corners[corner_to_use]: corner_candidates[corner_to_use][0]}, { 1: distances[1], 2: distances[2], corners[corner_to_use]: (len(nx.dijkstra_path(graph, corners[corner_to_use], point2find)) - 1) * factor})

        if len(candidates2) == 1:
            candidates = candidates2
        else:
            candidates2 = find_candidates({1: coords[1], corners[corner_to_use]: corner_candidates[corner_to_use][0], 3: coords[3]}, { 1: distances[1], corners[corner_to_use]: (len(nx.dijkstra_path(graph, corners[corner_to_use], point2find)) - 1) * factor, 3: distances[3]})
            if len(candidates2) == 1:
                candidates = candidates2[0]
            else:
                candidates2 = find_candidates({corners[corner_to_use]: corner_candidates[corner_to_use][0], 2: coords[2], 3: coords[3]}, { corners[corner_to_use]: (len(nx.dijkstra_path(graph, corners[corner_to_use], point2find)) - 1) * factor, 2: distances[2], 3: distances[3]})
                if len(candidates2) == 1:
                    candidates = candidates2[0]
    return candidates[0]


def find_diagonals(candidates1, candidates2, side_length):
    return [x for x in candidates1 if (x[0] + side_length, x[1] + side_length) in candidates2 or (x[0] - side_length, x[1] - side_length) in candidates2 or (x[0] + side_length, x[1] - side_length) in candidates2 or (x[0] - side_length, x[1] + side_length) in candidates2]

def find_octagonals(candidates1, candidates2, side_length):
    return [x for x in candidates1 if (x[0] + side_length, x[1]) in candidates2 or (x[0] - side_length, x[1]) in candidates2 or (x[0], x[1] - side_length) in candidates2 or (x[0], x[1] + side_length) in candidates2]


def find_candidates(coords, distances):
    keys = list(coords.keys())
    x1, y1 = coords[keys[0]]
    candidates = []
    for distx in range(-distances[keys[0]], distances[keys[0]] + 1):
        rest = distances[keys[0]] - abs(distx)
        for disty in {rest, -rest}:
            coord = (x1 + distx, y1 + disty)
            if abs(coord[0] - coords[keys[1]][0]) + abs(coord[1] - coords[keys[1]][1]) == distances[keys[1]] and abs(coord[0] - coords[keys[2]][0]) + abs(coord[1] - coords[keys[2]][1]) == distances[keys[2]]:
                candidates.append(coord)
    return candidates

    

def solve(data, part2_coords = {1: (47,30), 2: (29,59), 3: (56,35)}, part2_point=2026):
    """Solve the puzzle for the given input"""
    # Part 1
    solution1 = find_center(data)

    # Part 2
    solution2 = find_coordinate(data, part2_coords, part2_point)
    return solution1, solution2

if __name__ == "__main__":
    puzzle_input = puzzle_input()
    solutions = solve(puzzle_input)
    print("\n".join(str(solution) for solution in solutions))
