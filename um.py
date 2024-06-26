
import re
import sys


def main():
    print(count(input("Text: ")))


def count(s):
    pattern = r"\b(um)\b"
    if rep := re.findall(pattern,s):
        return len(rep)


if __name__ == "__main__":
    main()
