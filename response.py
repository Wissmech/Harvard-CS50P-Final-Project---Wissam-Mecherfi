import validators


def main():
    result = validators.email(input("What's your email address?"))
    if result:
        print("Valid")
    else:
        print("Invalid")

if __name__ == "__main__":
    main()
