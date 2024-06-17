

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
            print("\n",txt)
            return
        else:
            txt = txt[:-len(name)+1]
            print(f"\n{txt}and {prenom}")
            return


main()
