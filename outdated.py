
months = [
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
                month,day,year = date.split("/")
                month,day,year = int(month),int(day),int(year)
                if year>=0 and year<10000 and month>=1 and month<=12 and day>=1 and day<=31:
                    print(f"{year:04}-{month:02}-{day:02}")
                    return

            elif date.count(",") == 1:
                mont_day,year = date.split(",")
                month,day = mont_day.split()
                day, year = int(day), int(year)
                month = month.strip().title()
                if month in months and int(day)<=31 and int(day)>=1 and int(year)<=9999 and int(year)>=1:
                    print(f"{year:04}-{months.index(month)+1:02}-{day:02}")
                    return

        except ValueError:
            pass
        except IndexError:
            pass



main()



