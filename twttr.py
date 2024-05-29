

def main():
    sentence = input("Input: ")
    print("Output:","".join([i for i in sentence if i not in {"a","A","e","E","i","I","o","O","u","U","y","Y"}]))


main()

