
import pytest
import sys
from twttr import shorten
import random as r


def test_basic():
    l = ['a','A','e','E','i','I','o','O','u','U']
    for vowel in l:
        num = r.randint(1,25)
        num_vowels = vowel*num
        assert shorten(num_vowels) == ""
    assert shorten(r.choice(l)) == ""


def gen_sentence(punctuation):
    l = ['a','A','e','E','i','I','o','O','u','U']
    s = ""
    for i in range(5):
        s+=punctuation
        for j in range(5):
            s+=r.choice(l)
    return s

def test_sentence_1():
    assert shorten(gen_sentence('_')) == "_____"

def test_sentence_2():
    assert shorten(gen_sentence('!')) == "!!!!!"

def test_sentence_3():
    assert shorten(gen_sentence(',')) == ",,,,,"

def test_sentence_4():
    assert shorten(gen_sentence('-')) == "-----"

def test_sentence_5():
    assert shorten(gen_sentence('?')) == "?????"


def test_numb():
    assert shorten("123") == "123"

def test_all():
    assert shorten("123!?!ABCaaaaAAAA") == "123!?!BC"

def test_uppercase():
    assert shorten("CMPTR00") == "CMPTR00"
