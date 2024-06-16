from random import choice
import sys
from pyfiglet import Figlet

figlet = Figlet()


def main():
    while True:
        try:
            if len(sys.argv) == 1:
                text = input("Input: ")
                f = choice(figlet.getFonts())
                figlet.setFont(font=f)

                print("Output:",figlet.renderText(text))
                return

            elif len(sys.argv) == 3:
                text = input("Input: ")
                t = sys.argv[1]
                name = sys.argv[2]

                if name not in figlet.getFonts() or t != "-f" and t != "--font":
                    print("Invalid usage")
                    sys.exit(1)

                figlet.setFont(font=name)
                print("Output:",figlet.renderText(text))
                return

            else:
                print("Invalid usage")
                sys.exit(1)

        except EOFError:   #Ctrl+D: to prevent cases where the user has misspelled the sentence
            pass

        except Exception:
            print("Invalid usage")
            sys.exit(1)

        except ValueError:
            print("Invalid usage")
            sys.exit(1)



main()
