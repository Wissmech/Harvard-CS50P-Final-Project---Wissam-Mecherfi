

def main():
    rep = 50
    while rep>0:
        print(f"Amount Due {rep}: ")
        coin_gave = int(input("Insert Coin: "))
        if coin_gave in {5,10,25}:
            rep-=coin_gave

main()
