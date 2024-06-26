
from um import count

def main():
    test_1()
    test_2()
    test_3()



def test_1():
    assert count("um           um") == 2

def test_2():
    assert count("UM") == 1

def test_3():
    assert count("cat") == 0
    assert count("yum um yumum") == 1
