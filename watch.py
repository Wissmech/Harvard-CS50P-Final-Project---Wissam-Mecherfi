
import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    p = 0
    c = 0
    pattern = r'src="([a-z]+):'
    if protocol := re.search(pattern,s,flags = re.IGNORECASE):
        p = protocol.group(1)
    pattern = r'embed/([a-z0-9]+)"'
    if code := re.search(pattern,s, flags = re.IGNORECASE):
        c = code.group(1)
    s = f"{p}://youtu.be/{c}"
    return s



if __name__ == "__main__":
    main()
