

from numb3rs import validate
from random import randint


def test_1():
    assert validate("266.0.0.0") == False
    assert validate("-1.0.0.0") == False
    assert validate("cat") == False
    assert validate("255.255.255.?????") == False
    assert validate("256.256.256.256") == False
    assert validate("") == False
    assert validate("255.255.255.255.255.255") == False
    assert validate("1000.1.1.1") == False
    assert validate("1.1000.1.1") == False
    assert validate("1.1.1000.1") == False
    assert validate("1.1.1.1000") == False
    assert validate("1") == False
    assert validate("1.1") == False
    assert validate("1.1.1") == False
    assert validate("1.1000.1000.1000") == False
    

def test_2():
    assert validate("127.0.0.0") == True
    assert validate("255.255.255.255") == True

def test_3():
    ip = f"{randint(0,500)}."*3+f"{randint(0,500)}"
    i = randint(1,4)
    if int(ip.split('.')[i])<0 or int(ip.split('.')[i])>255:
        assert validate(ip) == False

