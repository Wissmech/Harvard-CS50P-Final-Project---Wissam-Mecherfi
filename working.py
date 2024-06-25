

import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    result = ""
    try:
        nb1 = r"(1[0-2]|[1-9])"
        nb2 = r"[0-5][0-9]"
        pattern = rf"(?P<first_hour>{nb1})(:(?P<first_min>{nb2}))? (?P<_h_>(A|P))M to (?P<second_hour>{nb1})(:(?P<second_min>{nb2}))? (?P<_m_>(A|P))M"

        if time := re.search(pattern,s):

            first_h = int(time.group(first_hour))
            first_m = int(time.group(first_min))
            first_t = int(time.group(_h_))

            second_h = int(time.group(second_hour))
            second_m = int(time.group(second_min))
            second_t = int(time.group(_m_))

            if first_h == second_h and first_t == second_t :
                raise ValueError()

            first_h,second_h = format_tw(first_t,second_t,first_h,second_h)

            result = f"{first_h:02}:{first_m:02} to {second_h:02}:{second_m:02}"

            return result

        else:
            raise ValueError()

    except ValueError:
        sys.exit(1)


def format_tw(first_t,second_t,first_h,second_h):

    match first_t,second_t:
        case ('A','A'):
            first_h%=12
            second_h%=12

        case ('A','P'):
            first_h%=12
            if second_h != 12:
                second_h += 12

        case ('P','A'):
            if first_h != 12:
                first_h+=12
            second_h%=12

        case ('P','P'):
            if first_h!=12:
                first_h+=12
            elif second_h!=12:
                second_h+=12
    return first_h,second_h



if __name__ == "__main__":
    main()
