

def main():
    while True:
        try:
            frac = input("Fraction: ")
            frac = frac.split("/")
            result = (int(frac[0])/int(frac[1]))*100
            if result<=1:
                print("E")
                return
            elif result>=99:
                print("F")
                return
            else:
                print(f"{result}%")
                return
        except ZeroDivisionError:
            pass
        except ValueError:
            pass

main()
