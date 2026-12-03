import solve_2026_03 as subject
import pytest

@pytest.fixture
def puzzle_input():
    return ["#...#", ".....", ".....", ".....", "#...#"]

@pytest.fixture
def puzzle_input2():
    return [".#..#", ".....", ".....", ".#..#", "....."]

@pytest.fixture
def puzzle_input3():
    return [".....", ".....", ".##..", ".##..", "....."]

@pytest.fixture
def puzzle_input4():
    return ["#.###", ".##.#", "##.##", ".#.#.", ".##.#"]

@pytest.fixture
def puzzle_input5():
    return ["#..#", ".##.", ".##.", "#..#"]

@pytest.fixture
def puzzle_input6():
    return ["#...#", ".....", "..#.#", ".....", "#.#.#"]

@pytest.fixture
def puzzle_input7():
    return ["#...#..", ".......", "..#...#", ".......", "#...#..", ".......", "..#...#"]

@pytest.fixture
def puzzle_input8():
    return [".##..", ".##.#", ".....", "#.##.", "..##."]

@pytest.fixture
def puzzle_input9():
    return ["#.#.#", ".....", "#.#.#", ".....", "#.#.#"]

@pytest.fixture
def puzzle_input10():
    return ["#####", "#####", "#####", "#####", "#####"]

@pytest.fixture
def puzzle_input11():
    return ["..#....","....#..",".#....#","...#...","#....#.","..#....","....#.."]

@pytest.fixture
def puzzle_input12():
    return ["#######", "#######", "#######", "#######", "#######", "#######", "#######"]

def test_parse_lines(puzzle_input, puzzle_input2, puzzle_input3, puzzle_input4, puzzle_input5, puzzle_input6, puzzle_input7, puzzle_input8, puzzle_input9, puzzle_input10):
    assert subject.parse_lines(puzzle_input) == (((0, 0), (4, 0), (0, 4), (4, 4)), 5, 5)
    assert subject.parse_lines(puzzle_input2) == (((1, 0), (4, 0), (1, 3), (4, 3)), 5, 5)
    assert subject.parse_lines(puzzle_input3) == (((1, 2), (2, 2), (1, 3), (2, 3)), 5, 5)
    assert subject.parse_lines(puzzle_input4) == (((0, 0), (2, 0), (3, 0), (4, 0), (1, 1), (2, 1), (4, 1), (0, 2), (1, 2), (3, 2), (4, 2), (1, 3), (3, 3), (1, 4), (2, 4), (4, 4)), 5, 5)
    assert subject.parse_lines(puzzle_input10) == (((0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (0, 4), (1, 4), (2, 4), (3, 4), (4, 4)), 5, 5)

def test_count_squares(puzzle_input, puzzle_input2, puzzle_input3, puzzle_input4, puzzle_input5, puzzle_input6, puzzle_input7, puzzle_input8, puzzle_input9, puzzle_input10):
    assert subject.count_squares(subject.parse_lines(puzzle_input)) == 1
    assert subject.count_squares(subject.parse_lines(puzzle_input2)) == 1
    assert subject.count_squares(subject.parse_lines(puzzle_input3)) == 1
    assert subject.count_squares(subject.parse_lines(puzzle_input4)) == 1
    assert subject.count_squares(subject.parse_lines(puzzle_input5)) == 2
    assert subject.count_squares(subject.parse_lines(puzzle_input6)) == 2
    assert subject.count_squares(subject.parse_lines(puzzle_input7)) == 2
    assert subject.count_squares(subject.parse_lines(puzzle_input8)) == 2
    assert subject.count_squares(subject.parse_lines(puzzle_input9)) == 5
    assert subject.count_squares(subject.parse_lines(puzzle_input10)) == 30

def test_count_squares_rotated(puzzle_input11, puzzle_input12):
    assert subject.count_squares_rotated(subject.parse_lines(puzzle_input11)) == 6
    assert subject.count_squares_rotated(subject.parse_lines(puzzle_input12)) == 196


def test_solve(puzzle_input4):
    data = subject.parse_lines(puzzle_input4)
    assert subject.solve(data) == (1,5)

