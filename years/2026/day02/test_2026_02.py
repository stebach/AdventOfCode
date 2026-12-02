import solve_2026_02 as subject
import pytest

def test_distance():
    assert subject.get_distance('roygbv') == 11
    assert subject.get_distance('vbgyor') == 30
    assert subject.get_distance('vvvvvv') == 35
def test_distance():
    assert subject.get_longest_distance('rybryb') == 32
    assert subject.get_longest_distance('vrvbvg') == 33
    assert subject.get_longest_distance('groovyyoyo') == 55
    assert subject.get_longest_distance('roygbvroygbvroygbv') == 103

def test_solve():
    data = "roygbvroygbvroygbv"
    assert subject.solve(data) == (23,103)

