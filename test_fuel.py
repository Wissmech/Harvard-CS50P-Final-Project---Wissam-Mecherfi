
import pytest
from fuel import convert, gauge


def test_1():
    with pytest.raises(ValueError):
        convert("cat")
    with pytest.raises(ValueError):
        convert("14/10")
    with pytest.raises(ZeroDivisionError):
        convert("1/0")

def test_2():
    assert gauge(0.1) == 'E'
    assert gauge(1) == 'E'
    assert gauge(99) == 'F'
    assert gauge(100) == 'F'
    assert gauge(99.5) == 'F'
    assert gauge(5) == "5%"
    assert convert("1/2") == 50




