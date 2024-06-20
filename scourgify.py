
import csv
import sys


def main():
     try:
        if len(sys.argv) < 2:
            raise ValueError("Too few command-line arguments")

        elif len(sys.argv) > 3:
            raise ValueError("Too many command-line arguments")

        elif sys.argv[1][-4:] != ".csv":
            raise ValueError("Not a CSV file")

        file1 = sys.argv[1]

        file2 = sys.argv[2]
        header2 = ["first","last","house"]
        table2 = []

        try:

            with open(file1, newline='') as csvfile1:
                reader = csv.DictReader(csvfile1)
                for row in reader:
                    row = row.values()
                    first,last = row[0].split(",")
                    first = first.strip()
                    last = last.strip()
                    row = {"first" : first, "last" : last, "house" : row[1]}
                    table2.append(row)

            with open(file2, 'w', newline='') as csvfile2:
                 writer = csv.DictWriter(csvfile2, fieldnames = header2)
                 writer.writeheader()
                 for row in range(len(table2)):
                    writer.writerow(row)

        except FileNotFoundError:
            sys.exit(f"Could not read {file1}",1)

    except ValueError as e:
        sys.exit(e)

main()
