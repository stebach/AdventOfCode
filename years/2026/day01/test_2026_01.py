import solve_2026_01 as subject
import pytest

@pytest.fixture
def puzzle_input():
    return [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]

def test_solve(puzzle_input):
    data = tuple(puzzle_input)
    assert subject.solve(data) == (186276,193050)

