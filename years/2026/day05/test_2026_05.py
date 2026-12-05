import solve_2026_05 as subject
import pytest

@pytest.fixture
def puzzle_input():
    return ['[9] [*9] [/2] [1->9] [oct] [bksp]']

def test_parse_lines(puzzle_input):
    assert subject.parse_lines(puzzle_input) == (
        (subject.TYPE_APPEND, 9),
        (subject.TYPE_MULTIPLY, 9),
        (subject.TYPE_DIVIDE, 2),
        (subject.TYPE_REPLACE, "1", "9"),
        (subject.TYPE_OCTAL,),
        (subject.TYPE_BACKSPACE,)
    )

def test_press_button():
    assert subject.press_button((subject.TYPE_APPEND, 3), 0) == 3
    assert subject.press_button((subject.TYPE_APPEND, 3), 3) == 33
    assert subject.press_button((subject.TYPE_MULTIPLY, 11), 0) == 0
    assert subject.press_button((subject.TYPE_MULTIPLY, 11), 123) == 1353
    assert subject.press_button((subject.TYPE_DIVIDE, 7), 118) == 16
    assert subject.press_button((subject.TYPE_DIVIDE, 7), 16) == 2
    assert subject.press_button((subject.TYPE_REPLACE, "1", "8"), 101) == 808
    assert subject.press_button((subject.TYPE_REPLACE, "0", "8"), 0) == 8
    assert subject.press_button((subject.TYPE_OCTAL,), 123) == 173
    assert subject.press_button((subject.TYPE_OCTAL,), 173) == 255
    assert subject.press_button((subject.TYPE_BACKSPACE,), 26) == 2
    assert subject.press_button((subject.TYPE_BACKSPACE,), 2) == 0
    assert subject.press_button((subject.TYPE_BACKSPACE,), 0) == 0

def test_solve(puzzle_input):
    data = subject.parse_lines(puzzle_input)
    assert subject.solve(data) == (4268, 35332647)

