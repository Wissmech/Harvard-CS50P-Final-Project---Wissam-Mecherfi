

def main():
    rep = 50
    sum = 0
    while rep>0:
        print(f"Amount Due {rep}: ")
        coin_gave = int(input("Insert Coin: "))
        if sum>=50:
            print(f"Change Owed: {sum-50}")
        if coin_gave in {5,10,25}:
            sum+=coin_gave
            rep-=coin_gave


main()
