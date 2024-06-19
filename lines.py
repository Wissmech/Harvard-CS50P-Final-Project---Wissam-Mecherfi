
import sys

def main():
    try:
        if len(sys.argv) == 1:
            raise ValueError("Too few command-line arguments")

        elif len(sys.argv) > 2:
            raise ValueError("Too many command-line arguments")

        elif sys.argv[1][-3:] != ".py":
            raise ValueError("Not a Python file")

        file_path = sys.argv[1]
        nb_lines = count_lines(file_path)
        print(nb_lines)

    except ValueError as e:
        print(e)
        sys.exit(1)


def count_lines(file_path):
    nb_lines = 0
    try:
        with open(file_path,'r') as file:
             for line in file:
                  if line.lstrip().startswith("#") or line.strip() == "":
                       continue
                  else:
                       nb_lines+=1
    except FileNotFoundError:
         print("File does not exist")
         sys.exit(1)
    return nb_lines


