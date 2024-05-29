

def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if len(s)>6 or len(s)<2:
        return False
    elif not s[:2].isalpha():
        return False
    elif " " in s or "!" in s or "?" in s or "," in s or "'" in s or "." in s or "/" in s or ";" in s or ":" in s or "-" in s or "_" in s:
        return False
    else:
         number_before = False
         for i in range(1,len(s)):
            if s[i].isdigit():
                if s[i] == 0:
                    if number_before == False:
                        return False
                    number_before = True
                if not s[i:].isdigit():
                    return False
    return True




main()
