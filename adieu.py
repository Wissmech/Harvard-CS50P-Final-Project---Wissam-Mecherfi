

def main():
    txt = "Adieu, adieu, to"
    rep = 0
    try:
        while True:
            prenom = input("Name: ")
            name = f" {prenom},"
            txt += name
            rep += 1

    except EOFError:
        if rep<=1:
            print("\n")
            print(txt)
            return
        else:
            txt = txt[:-len(name)+1]
            print("\n")
            print(f"{txt}and {prenom}")
            return


main()
