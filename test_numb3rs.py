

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

def test_2():
    assert validate("127.0.0.0") == True
    assert validate("255.255.255.255") == True
    # assert validate("   255.255.255.255") == True

def test_3():
    ip = f"{randint(0,255)}."*3+f"{randint(0,255)}"
    i = randint(1,3)
    if int(ip.split('.')[0])<0 or int(ip.split('.')[0])>255:
        assert validate(ip) == False
    elif int(ip.split('.')[i])<0 or int(ip.split('.')[i])>255:
        assert validate(ip) == False

