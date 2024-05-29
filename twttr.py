

def main():
    sentence = input("Input: ")
    print("".join([i for i in sentence if i not in {"a","A","e","E","i","I","o","O","u","U"}]))


main()

