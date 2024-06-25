

import re
import sys


def main():
    try:
        result = convert(input("Hours: ")))
        if result == False:
            raise ValueError("ValueError")
        print(result)
    except ValueError as e:
        sys.exit(e)

def convert(s):
    result = ""
    try:
        nb1 = r"(1[0-2]|[1-9])"
        nb2 = r"[0-9]?[0-9]"
        pattern = rf"(?P<first_hour>{nb1})(:(?P<first_min>{nb2}))? (?P<_h_>(A|P))M to (?P<second_hour>{nb1})(:(?P<second_min>{nb2}))? (?P<_m_>(A|P))M"

        if time := re.search(pattern,s):

            first_h = int(time.group('first_hour'))
            first_t = time.group('_h_')
            second_h = int(time.group('second_hour'))
            second_t = time.group('_m_')

            first_m, second_m = format_min(time.group('first_min'),time.group('second_min'))
            first_h,second_h = format_tw(first_t,second_t,first_h,second_h)

            if first_h == second_h and first_t == second_t :
                return False
            elif first_m == None or second_m == None:
                return False

            result = f"{first_h:02}:{first_m:02} to {second_h:02}:{second_m:02}"

            return result

        else:
            return False

    except ValueError:
        return False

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
            if second_h!=12:
                second_h+=12
    return first_h,second_h


def format_min(first_m,second_m):

    match first_m,second_m:
        case (None,None):
            first_m = 0
            second_m = 0
        case (None,i):
            first_m = 0
            if int(i)>59 or int(i)<0 or i!=f"{i:02}":
                second_m = None
        case (i, None):
            if int(i)>59 or int(i)<0 or i!=f"{i:02}":
                first_m = None
            second_m = 0
        case (i,j):
            if int(i)>59 or int(i)<0 or i!=f"{i:02}":
                first_m = None
            if int(j)>59 or int(j)<0 or j!=f"{j:02}":
                second_m = None
    return first_m,second_m


if __name__ == "__main__":
    main()
