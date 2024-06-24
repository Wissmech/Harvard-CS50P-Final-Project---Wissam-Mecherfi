
import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    pattern_code = r'embed/([a-z0-9]+)"'

    if "youtube" in s and (code := re.search(pattern_code,s, flags = re.IGNORECASE)):
        code = code.group(1)
        s = f"https://youtu.be/{code}"
        return s
    return None



if __name__ == "__main__":
    main()
