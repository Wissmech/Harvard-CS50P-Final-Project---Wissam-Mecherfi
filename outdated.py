
month = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]
def main():
    while True:
        try:
            date = input("Date: ").strip().title()
            if date.count("/") == 2:
                date = date.split("/")
                if len(date) == 3 and int(date[2])>=0 and int(date[2])<10000 and int(date[0])>=1 and int(date[0])<=12 and int(date[1])>=1 and int(date[1])<=31:
                    print(f"{int(date[2]):04}-{int(date[0]):02}-{int(date[1]):02}")
                    return
            elif date.count(",") == 1:
                date.replace(",", "")
                date = date.split()
                if len(date) == 3 and date[0] in month and int(date[1])<=31 and int(date[1])>=1 and int(date[2])<=9999 and int(date[2])>=1:
                    print(f"{int(date[2]):04}-{month.index(date[0])+1:02}-{int(date[1]):02}")
                    return
        except ValueError:
            pass
        except IndexError:
            pass



main()



