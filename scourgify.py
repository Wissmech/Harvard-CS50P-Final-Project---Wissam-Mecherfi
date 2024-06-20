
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

        if not is_open_file(file1):
            raise FileNotFoundError(f"Could not read {file1}")


        with open(file1, newline='') as csvfile1:
            reader = csv.DictReader(csvfile1)
            for row in reader:
                row = list(row.values())
                first,last = row[0].split(",")
                first = first.strip()
                last = last.strip()
                row = {"first" : first, "last" : last, "house" : row[1]}
                table2.append(row)

        with open(file2, 'w', newline='') as csvfile2:
            writer = csv.DictWriter(csvfile2, fieldnames = header2)
            writer.writeheader()
            for row in table2:
                writer.writerow(row)

        return file2

    except FileNotFoundError as e:
        sys.exit(e)
    except ValueError as e:
        sys.exit(e)




def is_open_file(file_path):   #return true si le file existe et false sinon
    try:
        with open(file_path,'r') as file:
            pass
    except FileNotFoundError:
        return False
    return True


main()
