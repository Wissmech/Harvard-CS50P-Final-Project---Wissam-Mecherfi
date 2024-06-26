import validators


def main():
    result = validators.email(input("What's your email address?"))
    # match result:
    #     case True:
    #         print("Valid")
    #     case False:
    #         print("Invalid")
    if result:
        print("Valid")
    else:
        print("Invalid")

if __name__ == "__main__":
    main()
