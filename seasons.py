
import sys
import re
import inflect
from datetime import date


p = inflect.engine()

class Date:
    def __init__(self,datetime):
        self.date = datetime

    @property
    def date(self):
        return self._date

    @date.setter
    def date(self,datetime):
        pattern = r"^(?P<year>[0-2][0-9][0-9][0-9])-(?P<month>(1[0-2]|0?[1-9]))-(?P<day>(0?[1-9]|[1-2][0-9]|3[0-1]))$"

        if match:= re.search(pattern,datetime):
            if match.group('year') == None or match.group('month') == None or match.group('day') == None:
                sys.exit("Invalid Date")

            year = match.group('year')
            month = match.group('month')
            day = match.group('day')
            date = list(map(int,(year,month,day)))
            self._date = date

        else:
            sys.exit("Invalid Date")

    def __sub__(self,other):
        date1 = self.date
        date2 = other.date
        date_res = list(map(lambda x,y : x-y ,date1,date2))
        date_res[0] = f"{date_res[0]:04}"
        date_res[1] = f"{date_res[1]:02}"
        date_res[2] = f"{date_res[2]:02}"
        date_res = "-".join(date_res)
        return Date(date_res)

    def __str__(self):
        return f"the date is : {self.date[1]} {self.date[2]} of {self.date[0]}"

    def get_year(self):
        return self.date[0]

    def get_month(self):
        return self.date[1]

    def get_day(self):
        return self.date[2]


    @classmethod
    def time_delta_min(cls,born_date):    #born_date est de type Date

        born_date = date(born_date.get_year(),born_date.get_month(),born_date.get_day())   # on convertit la born_date en type : datetime.day
        current_time = date.today()
        time_delta = current_time - born_date
        tot_minutes = int(time_delta.total_seconds()/60)
        return tot_minutes



# date1 = Date("2004-05-07")
# date2 = Date("2003-06-01")


# print(date1.get_year())
# print(date1.get_month())
# print(date1.get_day())

# print(Date.time_delta_min(date1))

# print(Date(str(datetime.date.today())))  ->   (2024, 6, 27)


def main():
    print(nb_txt(input("Date of Birth: ")))

def nb_txt(datee):
    datee = Date(datee)
    date_min = Date.time_delta_min(datee)
    date_min_str = p.number_to_words(date_min).capitalize()
    pattern = r'\band\b '   # the space count ... =)
    repl = ""
    date_min_str = re.sub(pattern,repl,date_min_str)
    return (f"{date_min_str} minutes")

if __name__ == "__main__":
    main()
