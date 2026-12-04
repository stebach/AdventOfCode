import solve_2026_04 as subject
import pytest

@pytest.fixture
def puzzle_input():
    return ["rgbrgbrgbr","?rv","o??v???y","??bg?v??","??b?????","???"]

@pytest.fixture
def puzzle_input2():
    return ["rro??", "?g", "?g???", "??r?????", "??g?", "??", "yy?v?o", "???v", "b?g??", "?y??v?or", "????r?o", "??", "?????", "?r??v?r"]

def test_min_instructions(puzzle_input, puzzle_input2):
    assert subject.min_instructions(puzzle_input[0]) == 3
    assert subject.min_instructions(puzzle_input[1]) == 2
    assert subject.min_instructions(puzzle_input[2]) == 5
    assert subject.min_instructions(puzzle_input[3]) == 4
    assert subject.min_instructions(puzzle_input[4]) == 1
    assert subject.min_instructions(puzzle_input[5]) == 1
    assert subject.min_instructions("".join(puzzle_input2)) == 16


def test_solve(puzzle_input, puzzle_input2):
    assert subject.solve(puzzle_input) == (16,29)
    assert subject.solve(puzzle_input2) == (31,16)

