
import re


def main():
    print(validate(input("IPv4 Address: ").strip()))


def validate(ip):
    
    s = r"(2[0-4][0-9]|25[0-5]|1[0-9][0-9]|[1-9][0-9]|[0-9])"
    pattern = rf"^{s}\.{s}\.{s}\.{s}$"
    return bool(re.fullmatch(pattern,ip))




if __name__ == "__main__":
    main()
