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
        else:
            txt2 = p.join(names)
            print(f"{txt} {txt2}")
            return


main()
