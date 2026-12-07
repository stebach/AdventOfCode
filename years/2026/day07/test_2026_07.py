import solve_2026_07 as subject
import pytest

@pytest.fixture
def puzzle_input():
    return ["A is at 10606,13707", "B is +17,-161 from A", "C is -91,+60 from D", "E is at 10379,13888", "G is +0,-0 from H", "SHOVEL is between F and C", "F is at 9960,13817", "D is between E and B"]

def test_parse_line(puzzle_input):
    assert subject.parse_line(puzzle_input[0]) == ['A', (subject.TYPE_AT, 10606, 13707)]
    assert subject.parse_line(puzzle_input[1]) == ['B', (subject.TYPE_FROM, 'A',    17, -161)]
    assert subject.parse_line(puzzle_input[2]) == ['C', (subject.TYPE_FROM, 'D', -91, 60)]
    assert subject.parse_line(puzzle_input[3]) == ['E', (subject.TYPE_AT, 10379, 13888)]
    assert subject.parse_line(puzzle_input[4]) == ['G', (subject.TYPE_FROM, 'H', 0, -0)]
    assert subject.parse_line(puzzle_input[5]) == ['SHOVEL', (subject.TYPE_BETWEEN, 'F', 'C')]
    assert subject.parse_line(puzzle_input[6]) == ['F', (subject.TYPE_AT, 9960, 13817)]
    assert subject.parse_line(puzzle_input[7]) == ['D', (subject.TYPE_BETWEEN, 'E', 'B')]

def test_parse_lines(puzzle_input):
    assert subject.parse_lines(puzzle_input) == {
        'A': [(subject.TYPE_AT, 10606, 13707)],
        'B': [(subject.TYPE_FROM, 'A',    17, -161)],
        'C': [(subject.TYPE_FROM, 'D', -91, 60)],
        'E': [(subject.TYPE_AT, 10379, 13888)],
        'G': [(subject.TYPE_FROM, 'H', 0, -0)],
        'SHOVEL': [(subject.TYPE_BETWEEN, 'F', 'C')],
        'F': [(subject.TYPE_AT, 9960, 13817)],
        'D': [(subject.TYPE_BETWEEN, 'E', 'B')]
    }

def test_solve(puzzle_input):
    data = tuple(map(subject.parse_line, puzzle_input))
    data = subject.parse_lines(puzzle_input)
    assert subject.solve(data) == (1,1)

