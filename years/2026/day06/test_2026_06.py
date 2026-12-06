import solve_2026_06 as subject
import pytest

@pytest.fixture
def puzzle_input():
    return ["7-8","6-9,8","1-4,6","5-7,6,2","9-2,4","3-1","8-3"]

def test_parse_lines(puzzle_input):
    assert subject.parse_lines(puzzle_input) == {
        7: (8,),
        6: (9,8),
        1: (4,6),
        5: (7,6,2),
        9: (2,4),
        3: (1,),
        8: (3,)
    }

def test_solve(puzzle_input):
    data = subject.parse_lines(puzzle_input)
    assert subject.solve(data, {1: (11,20), 2: (10,22), 3: (12, 20)}, 7) == (6,(12,22))

