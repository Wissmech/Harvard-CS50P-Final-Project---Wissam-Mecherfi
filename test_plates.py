
from plates import is_valid


def test_1():
    assert is_valid("AA") == True


def test_2():
    assert is_valid("abcdefg") == False

#" " in s or "!" in s or "?" in s or "," in s or "'" in s or "." in s or "/" in s or ";" in s or ":" in s or "-" in s or "_"

def test_3():
    assert is_valid("AAA222") == True

def test_4():
    for i in {",", "'", "?", "!", "_", " ", ".", "/", ":", "-", ";"}:
        assert is_valid(f"AA{i}") == False


def test_5():
    assert is_valid("123") == False

def test_6():
    assert is_valid("AA22AA") == False

def test_7():
    assert is_valid("AA0") == False

