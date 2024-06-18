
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


