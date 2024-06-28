
from seasons import nb_txt
import pytest


def main():
    test_1()
    test_2()


def test_1():
    with pytest.raises(SystemExit):
        nb_txt("cat")
    with pytest.raises(SystemExit):
        nb_txt("2003 04 06")
    with pytest.raises(SystemExit):
        nb_txt("February Nine of 2003")

def test_2():
    assert nb_txt("2003-04-06") == "Eleven million, one hundred sixty-five thousand, seven hundred sixty one minutes "




if __name__ == "__main__":
    main()
