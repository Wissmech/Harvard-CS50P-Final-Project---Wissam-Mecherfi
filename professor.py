
import random
import sys

def main():
    lvl = get_level()
    error = "EEE"
    total = 0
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
            if level not in [1,2,3]:
                raise ValueError()
            break
        except ValueError:
            pass
    return level

def generate_integer(lvl):
    try:
        if lvl not in [1,2,3]:
            raise ValueError()
        return random.randint(10**(lvl-1),(10**(lvl))-1)
    except ValueError:
        pass


if __name__ == "__main__":
    main()
