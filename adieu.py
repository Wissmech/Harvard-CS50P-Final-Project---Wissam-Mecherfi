

def main():
    txt = "Adieu, adieu, to"
    names = []
    try:
        while True:
            names.append(input("Name: "))

    except EOFError:
        print("\n")
        if len(names)==0:
            print(txt)
            return
        elif len(names) == 1:
            print(f"{txt} {names[0]}")
        else:
            txt2 = ", ".join(names[:-1]) + ", and " + names[-1]
            print(f"{txt} {txt2}")
            return


main()
