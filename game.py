import random
import sys

def main():
    while True:
        try:
            nb_max = int(input("Level: "))
            nb_to_guess = random.randint(1,nb_max)    #with this line we are sure that nb_max>0 if it is not the case there is an error raised ...
            while True:
                try:
                    nb_from_user = int(input("Guess: "))

                    if nb_from_user<0:
                        raise ValueError()

                    elif nb_to_guess == nb_from_user:
                        print("Just right!")
                        sys.exit()
                    elif nb_from_user<=nb_to_guess:
                        print("Too small!")
                    elif nb_from_user>=nb_to_guess:
                        print("Too large!")

                except (ValueError,Exception):
                    pass
        except (ValueError,Exception):
            pass



main()
