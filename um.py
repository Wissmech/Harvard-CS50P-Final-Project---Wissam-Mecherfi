
import re
import sys


def main():
    print(count(input("Text: ")))


def count(s):
    pattern = r"(\Wum\W| um |\Wum | um\W|^um|\Wum$)"
    if rep := re.search(pattern,s):
        return len(rep)


if __name__ == "__main__":
    main()
