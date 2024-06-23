
import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    pattern = r"^[0-2]?[0-5]?[0-5]\.([0-2]?[0-5]?[0-5]\.){2}[0-2]?[0-5]?[0-5]$"
    return bool(re.fullmatch(pattern,ip))


if __name__ == "__main__":
    main()
