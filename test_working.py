

from working import convert,format_min,format_tw

def test_1():
    assert convert("cat") == False
    assert convert("5 pm to 9 pm") == False
    assert convert("") == False


def test_2():
    assert convert("5:1 AM to 9 PM") == False
    assert convert("5: AM to 9: PM") == False
    assert convert("5AM to 9PM") == False
    assert convert("12:60 AM to 9:00 PM") == False
    assert convert("5:00 PM to 13:00 PM") == False

def test_3():
    assert convert("5 PM to 9 PM") == "17:00 to 21:00"
    assert convert("5:00 PM to 9 PM") == "17:00 to 21:00"
    assert convert("5 AM to 9 PM") == "05:00 to 21:00"
    assert convert("5:00 AM to 9 PM") == "05:00 to 21:00"
