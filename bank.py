

def main():
    greeting = input("Greeting: ")
    if greeting.strip().title()[:5] == "Hello":
        print("$100")
    elif greeting.strip().title()[0] == 'H':
        print("$20")
    else:
        print("$0")


main()
