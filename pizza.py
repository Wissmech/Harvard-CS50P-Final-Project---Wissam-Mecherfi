
import sys
import tabulate
import csv


def main():
    try:
        if len(sys.argv) == 1:
            raise ValueError("Too few command-line arguments")

        elif len(sys.argv) > 2:
            raise ValueError("Too many command-line arguments")

        elif sys.argv[1][-4:] != ".csv":
            raise ValueError("Not a CSV file")

        headers = []
        table = []
        file = sys.argv[1]

        with open(file, newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            first_row = reader.readline().split()
            for header in first_row:
                headers.append(header)
            for row in reader:
                r = row.split()
                table.append(r[1:])
            print(tabulate(table, headers, tablefmt="grid"))

    except ValueError as e:
        print(e)
        sys.exit(1)


main()
