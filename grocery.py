

def main():
    d = {}
    while True:
        try:
            grocery = input().strip().lower()
            if grocery in d.keys():
                d[grocery]+=1
            else:
                d[grocery] = 1
        except EOFError:
            for item in sorted(d.keys()):
                print(f"{d[item]} {item.upper()}")
            return


main()
