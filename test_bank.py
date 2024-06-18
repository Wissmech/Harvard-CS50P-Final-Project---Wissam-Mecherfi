
from bank import value


def test_1():
    assert value("Hello_abcde") == 0

def test_2():
    assert value("H_abcde") == 20

def test_3():
    assert value("abcde") == 100

def test_4():
    assert value("123456789") == 0

