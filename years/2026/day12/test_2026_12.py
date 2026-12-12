import solve_2026_12 as subject
import pytest

@pytest.fixture
def puzzle_input():
    return ['Room "T":','','92tt9','2929t','TTt2T','ttt29','99t9t','','##.##','##..#','..#..','#...#','##.##','','','Room "t":','','t9tt9','9t2tt','t9t9t','tt22t','9tt29','','##.##','##..#','..#..','#..##','##.##','','','Room "9":','','92229','ttt9t','t2ttt','t9t29','9tt9t','','##.##','###.#','..#..','#.###','##.##','','','Room "2":','','92299','222t2','222t2','9t222','29229','','##.##','#..##','..#..','##..#','##.##']

def test_parse_lines(puzzle_input):
    assert subject.parse_lines(puzzle_input) == {
        'T': (
            ('92tt9', '2929t', 'TTt2T', 'ttt29', '99t9t'),
            {
                tuple(sorted(('n','e'))): 5,
                tuple(sorted(('n','s'))): 7,
                tuple(sorted(('n','w'))): 9,
                tuple(sorted(('e','s'))): 5,
                tuple(sorted(('e','w'))): 7,
                tuple(sorted(('s','w'))): 5,
                tuple(sorted(('n','l'))): 9,
                tuple(sorted(('e','l'))): 7,
                tuple(sorted(('s','l'))): 5,
                tuple(sorted(('w','l'))): float('inf'),
                tuple(sorted(('n','r'))): 5,
                tuple(sorted(('e','r'))): float('inf'),
                tuple(sorted(('s','r'))): 5,
                tuple(sorted(('w','r'))): 7,
                tuple(sorted(('l','r'))): 7
            }
        ),
        't': (
            ('t9tt9', '9t2tt', 't9t9t', 'tt22t', '9tt29'),
            {
                tuple(sorted(('n','e'))): 5,
                tuple(sorted(('n','s'))): float('inf'),
                tuple(sorted(('n','w'))): float('inf'),
                tuple(sorted(('e','s'))): float('inf'),
                tuple(sorted(('e','w'))): float('inf'),
                tuple(sorted(('s','w'))): 5,
                tuple(sorted(('n','l'))): float('inf'),
                tuple(sorted(('e','l'))): float('inf'),
                tuple(sorted(('s','l'))): 5,
                tuple(sorted(('w','l'))): float('inf'),
                tuple(sorted(('n','r'))): 5,
                tuple(sorted(('e','r'))): float('inf'),
                tuple(sorted(('s','r'))): float('inf'),
                tuple(sorted(('w','r'))): float('inf'),
                tuple(sorted(('l','r'))): float('inf')
            }
        ),
        '9': (
            ('92229', 'ttt9t', 't2ttt', 't9t29', '9tt9t'),
            {
                tuple(sorted(('n','e'))): float('inf'),
                tuple(sorted(('n','s'))): float('inf'),
                tuple(sorted(('n','w'))): float('inf'),
                tuple(sorted(('e','s'))): float('inf'),
                tuple(sorted(('e','w'))): float('inf'),
                tuple(sorted(('s','w'))): float('inf'),
                tuple(sorted(('n','l'))): float('inf'),
                tuple(sorted(('e','l'))): float('inf'),
                tuple(sorted(('s','l'))): float('inf'),
                tuple(sorted(('w','l'))): float('inf'),
                tuple(sorted(('n','r'))): float('inf'),
                tuple(sorted(('e','r'))): float('inf'),
                tuple(sorted(('s','r'))): float('inf'),
                tuple(sorted(('w','r'))): float('inf'),
                tuple(sorted(('l','r'))): float('inf')
            }
        ),
        '2': (
            ('92299', '222t2', '222t2', '9t222', '29229'),
            {
                tuple(sorted(('n','e'))): float('inf'),
                tuple(sorted(('n','s'))): float('inf'),
                tuple(sorted(('n','w'))): 5,
                tuple(sorted(('e','s'))): 5,
                tuple(sorted(('e','w'))): float('inf'),
                tuple(sorted(('s','w'))): float('inf'),
                tuple(sorted(('n','l'))): 5,
                tuple(sorted(('e','l'))): float('inf'),
                tuple(sorted(('s','l'))): float('inf'),
                tuple(sorted(('w','l'))): float('inf'),
                tuple(sorted(('n','r'))): float('inf'),
                tuple(sorted(('e','r'))): float('inf'),
                tuple(sorted(('s','r'))): 5,
                tuple(sorted(('w','r'))): float('inf'),
                tuple(sorted(('l','r'))): float('inf')
            }

        )
    }

def test_expand(puzzle_input):
    data = subject.parse_lines(puzzle_input)
    assert subject.expand(data, 1) == 40
    assert subject.expand(data, 2) == 222
    assert subject.expand(data, 3) == 1168
    assert subject.expand(data, 4) == 6006
    assert subject.expand(data, 9) == 19472200

def test_solve(puzzle_input):
    data = subject.parse_lines(puzzle_input)
    assert subject.solve(data) == (19472200,1)

