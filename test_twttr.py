
from twttr import shorten
import random as r


def test_basic():
    l = ['a','A','e','E','i','I','o','O','u','U']

    assert shorten("AAAAA") == ""
    assert shorten("aaaaa") == ""
    assert shorten("UUUUU") == ""
    assert shorten("uuuuu") == ""
    assert shorten("EEEEE") == ""
    assert shorten("eeeee") == ""
    assert shorten("IIIII") == ""
    assert shorten("iiiii") == ""
    assert shorten("OOOOO") == ""
    assert shorten("ooooo") == ""
    assert shorten(r.choice(l)) == ""

def gen_sentence(punctuation):
    l = ['a','A','e','E','i','I','o','O','u','U']
    s = ""
    for i in range(5):
        s+=punctuation
        for j in range(5):
            s+=r.choice(l)
    return s


def test_sentences():
    assert shorten(gen_sentence('_')) == "_____"
    assert shorten(gen_sentence('!')) == "!!!!!"
    assert shorten(gen_sentence('?')) == "?????"
    assert shorten(gen_sentence('-')) == "-----"
    assert shorten(gen_sentence(',')) == ",,,,,"



