
import re
import sys


def main():
    print(count(input("Text: ")))


def count(s):
    pattern = r"\bum\b"
    if rep := re.findall(pattern,s, flags = re.IGNORECASE):
        return len(rep)
    


if __name__ == "__main__":
    main()
