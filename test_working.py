

from working import convert
import pytest


def main():
    test_1()
    test_2()
    test_3()


def test_1():
    with pytest.raises(ValueError):
        convert("cat")
    with pytest.raises(ValueError):
        convert("5 pm to 9 pm")
    with pytest.raises(ValueError):
        convert("")


def test_2():
    with pytest.raises(ValueError):
        convert("5:1 AM to 9 PM")
    with pytest.raises(ValueError):
        convert("5: AM to 9: PM")
    with pytest.raises(ValueError):
        convert("5AM to 9PM")
    with pytest.raises(ValueError):
        convert("12:60 AM to 9:00 PM")
    with pytest.raises(ValueError):
        convert("5:00 PM to 13:00 PM")

def test_3():
    assert convert("5 PM to 9 PM") == "17:00 to 21:00"
    assert convert("5:00 PM to 9 PM") == "17:00 to 21:00"
    assert convert("5 AM to 9 PM") == "05:00 to 21:00"
    assert convert("5:00 AM to 9 PM") == "05:00 to 21:00"
    assert convert("12:59 AM to 9 PM") == "00:59 to 21:00"

if __name__ == "__main__":
    main()
