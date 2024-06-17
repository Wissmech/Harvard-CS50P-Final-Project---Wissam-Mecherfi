import inflect


p = inflect.engine()

def main():
    txt = "Adieu, adieu, to"
    names = []
    try:
        while True:
            names.append(input("Name: "))

    except EOFError:
        if len(names)==0:
            print(txt)
            return
        elif len(names) == 1:
            print(f"{txt} {names[0]}")
        else:
            txt2 = p.join(names)
            print(f"{txt} {txt2}")
            return


main()
