

from numb3rs import validate


def test_1():
    assert validate("266.0.0.0") == False
    assert validate("-1.0.0.0") == False
    assert validate("cat") == False
    assert validate("255.255.255.?????") == False
    assert validate("256")


def test_2():
    assert validate("127.0.0.0") == True
    assert validate("255.255.255.255") == True
