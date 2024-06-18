

import sys
from twttr import shorten
import random as r


def test_basic():
    l = ['a','A','e','E','i','I','o','O','u','U']
    try:
        assert shorten("AAAAA") == ""
    except AssertionError:
        sys.exit(1)

    try:
        assert shorten("aaaaa") == ""
    except AssertionError:
        sys.exit(1)

    try:
        assert shorten("UUUUU") == ""
    except AssertionError:
        sys.exit(1)

    try:
        assert shorten("uuuuu") == ""
    except AssertionError:
        sys.exit(1)

    try:
        assert shorten("EEEEE") == ""
    except AssertionError:
        sys.exit(1)

    try:
        assert shorten("eeeee") == ""
    except AssertionError:
        sys.exit(1)

    try:
        assert shorten("IIIII") == ""
    except AssertionError:
        sys.exit(1)

    try:
        assert shorten("iiiii") == ""
    except AssertionError:
        sys.exit(1)

    try:
        assert shorten("OOOOO") == ""
    except AssertionError:
        sys.exit(1)

    try:
        assert shorten("ooooo") == ""
    except AssertionError:
        sys.exit(1)

    try:
        assert shorten(r.choice(l)) == ""
    except AssertionError:
        sys.exit(1)


def gen_sentence(punctuation):
    l = ['a','A','e','E','i','I','o','O','u','U']
    s = ""
    for i in range(5):
        s+=punctuation
        for j in range(5):
            s+=r.choice(l)
    return s


def test_sentences():

    try:
        assert shorten(gen_sentence('_')) == "_____"
    except AssertionError:
        sys.exit(1)

    try:
        assert shorten(gen_sentence('!')) == "!!!!!"
    except AssertionError:
        sys.exit(1)

    try:
        assert shorten(gen_sentence('?')) == "?????"
    except AssertionError:
        sys.exit(1)

    try:
        assert shorten(gen_sentence('-')) == "-----"
    except AssertionError:
        sys.exit(1)

    try:
        assert shorten(gen_sentence(',')) == ",,,,,"
    except AssertionError:
        sys.exit(1)


