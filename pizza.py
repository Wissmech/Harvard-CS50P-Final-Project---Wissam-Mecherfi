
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
        table = []   # va devenir une liste de liste
        file = sys.argv[1]

        with open(file, newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            headers = reader.fieldnames
            for row in reader:
                table.append(list(row.values()))    #reader est la version dictionnaire du fichier csv, row.keys() contient les entetes (valable pour toutes les rows) et row.values() c'est la valeur de chaque entete
            print(tabulate.tabulate(table, headers, tablefmt="grid"))

    except ValueError as e:
        print(e)
        sys.exit(1)


main()
