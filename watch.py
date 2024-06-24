
import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    pattern_ytb = r'youtube'
    if ytb := re.search(pattern_ytb,s,flags = re.IGNORECASE):
        ytb = ytb.group(1)
        if not ytb: return None
    pattern_code = r'embed/([a-z0-9]+)"'
    if code := re.search(pattern_code,s, flags = re.IGNORECASE):
        code = code.group(1)
    s = f"https://youtu.be/{code}"
    return s



if __name__ == "__main__":
    main()
