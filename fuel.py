from math import ceil
def main():
    while True:
        try:
            frac = input("Fraction: ")
            frac = frac.split("/")
            result = (int(frac[0])/int(frac[1]))*100
            if result<=1:
                print("E")
                return
            elif result>=99 and result<=100:
                print("F")
                return
            elif result>100:
                pass
            else:
                print(f"{result:.0f}%")
                return
        except ZeroDivisionError:
            pass
        except ValueError:
            pass

main()
