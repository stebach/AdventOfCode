import solve_2026_11 as subject
import pytest

@pytest.fixture
def puzzle_input():
    return ['acc = acc + 48 if acc < 460','acc = 1538 - acc','acc = 2109 - acc if acc > 1055','acc = acc + 513','acc = acc + -8 if acc > 1554','acc = 3937 - acc','acc = 4773 - acc if acc > 2385','acc = acc + 1 if acc > 2380','acc = 4765 - acc if acc < 2382','acc = acc + -1 if acc < 2384','acc = 4769 - acc if acc < 2385','acc = acc + -359']

def test_parse_line(puzzle_input):
    assert tuple(map(subject.parse_line, puzzle_input)) == (
        ('+',48,'<',460),
        ('-',1538),
        ('-',2109,'>',1055),
        ('+',513),
        ('+',-8,'>',1554),
        ('-',3937),
        ('-',4773,'>',2385),
        ('+',1,'>',2380),
        ('-',4765,'<',2382),
        ('+',-1,'<',2384),
        ('-',4769,'<',2385),
        ('+',-359)
    )

def test_find_inputs_for(puzzle_input):
    data = tuple(map(subject.parse_line, puzzle_input))
    assert subject.find_inputs_for(data, 2026) == 40
def test_solve(puzzle_input):
    data = tuple(map(subject.parse_line, puzzle_input))
    assert subject.solve(data) == (3545,40)

