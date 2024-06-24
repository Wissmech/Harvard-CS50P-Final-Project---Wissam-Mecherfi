
import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    pattern = r'src="([a-z]+:)'
    protocol = re.search(pattern,s,flags = re.IGNORECASE)
    protocol.group(1)
    pattern = r'embed/([a-zA-Z]+)"'
    code = re.search(pattern,s, flags = re.IGNORECASE)
    code.group(1)
    s = f"{protocol}://youtu.be/{code}"
    return s 



if __name__ == "__main__":
    main()
