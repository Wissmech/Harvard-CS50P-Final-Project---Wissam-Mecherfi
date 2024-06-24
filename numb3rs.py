
import re


def main():
    print(validate(input("IPv4 Address: ").strip()))


def validate(ip):
    if 0<=int(ip.split(".")[0])<=255:
        s = r"(25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9]?[0-9])"
        pattern = rf"^{s}\.{s}\.{s}\.{s}$"
        return bool(re.fullmatch(pattern,ip))
    return False




if __name__ == "__main__":
    main()
