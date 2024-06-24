
import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    p = 0
    c = 0
    pattern_ytb = r'youtube'
    if protocol := re.search(pattern_ytb,s,flags = re.IGNORECASE):
        p = protocol.group(1)
    else: return p
    pattern_code = r'embed/([a-z0-9]+)"'
    if code := re.search(pattern_code,s, flags = re.IGNORECASE):
        c = code.group(1)
    else: return c
    s = f"{p}://youtu.be/{c}"
    return s



if __name__ == "__main__":
    main()
