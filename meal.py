

def main():
    time = input("What time is it?")
    time = convert(time)
    match time:
        case time if 7<=time<=8:
            print("breakfast time")
        case time if 12<=time<=13:
            print("lunch time")
        case time if 18<=time<=19:
            print("dinner time")

def convert(time):
    min = int(time.split(":")[1])/60
    return int(time.split(":")[0]) + min


if __name__ == "__main__":
    main()
