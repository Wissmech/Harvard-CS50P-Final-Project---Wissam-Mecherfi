import random


def main():
    while True:
        try:
            nb_max = int(input("Level: "))
            nb_to_guess = random.randint(1,nb_max)
            while True:
                try:
                    nb_from_user = int(input("Guess: "))

                    if nb_from_user<0:
                        raise ValueError()

                    elif nb_to_guess == nb_from_user:
                        print("Just right!")
                        return
                    elif nb_from_user<=nb_to_guess:
                        print("Too small!")
                    elif nb_from_user>=nb_to_guess:
                        print("Too large!")

                except (ValueError,Exception):
                    pass
        except (ValueError,Exception):
            pass



main()
