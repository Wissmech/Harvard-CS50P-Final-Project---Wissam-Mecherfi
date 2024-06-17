
import random

def main():
    lvl = get_level()
    error = "EEE"
    total = 0
    for i in range(10):
        x = generate_integer(lvl)
        y = generate_integer(lvl)
        result = x + y
        rep = 0
        while rep<3:
            try:
                answer = int(input(f"{x} + {y} = "))
                if answer==result:
                    total+=1
                    break
                print(error)
                rep+=1
            except (ValueError,Exception):
                pass
    print(f"Score: {total}")
    return


def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if level!=1 and level!=2 and level!=3:
                raise ValueError()
            return level
        except (ValueError,Exception):
            pass

def generate_integer(lvl):
    try:
        if lvl not in [1,2,3]:
            raise ValueError()
        return random.randint(10**(lvl-1),(10**(lvl))-1)
    except ValueError as e:
        return e


if __name__ == "__main__":
    main()
