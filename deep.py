
def main():
    answer = input("What is the Answer to the Great Question of Life, the Universe, and Everything?")
    if answer.strip() == "42" or answer.strip().title() == "Forty-Two" or answer.strip().title() == "Forty Two":
        print("Yes")
    else:
        print("No")

main()

