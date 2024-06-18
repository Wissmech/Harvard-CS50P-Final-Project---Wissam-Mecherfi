
import random
import sys

def main():
    lvl = get_level()
    error = "EEE"
    total = 0
    answer = 0
    for i in range(10):
        x = generate_integer(lvl)
        y = generate_integer(lvl)
        result = x + y
        for j in range(3):
            try:
                answer = int(input(f"{x} + {y} = "))
                if answer==result:
                    total+=1
                    break
                print(error)
            except ValueError:
                print(error)
                pass
        if answer!=result:
            print(f"{x} + {y} = {result}")

    print(f"Score: {total}")
    sys.exit()


def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if level in [1,2,3]:
                return level
        except ValueError:
            pass

def generate_integer(lvl):
    match lvl:
        case 1:
            return random.randint(0,9)
        case 2:
            return random.randint(10,99)
        case 3:
            return random.randint(100,999)
    raise ValueError()



if __name__ == "__main__":
    main()
