import solve_2026_08 as subject
import pytest

@pytest.fixture
def puzzle_input():
    return ['Seed: abcde','Password start: 60','Password length: 8']

def test_parse_lines(puzzle_input):
    assert subject.parse_lines(puzzle_input) == (
        'abcde',60,8
    )

def test_solve(puzzle_input):
    data = subject.parse_lines(puzzle_input)
    assert subject.solve(data) == ('dceacbed','edebcaac')

