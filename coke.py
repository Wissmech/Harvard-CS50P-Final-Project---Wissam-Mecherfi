
import time

def main():
    due = 50
    sum = 0
    while due>0:
        print(f"Amount Due: {due} ")
        time.sleep(2)
        coin_gave = int(input("Insert Coin: "))
        if coin_gave in {5,10,25}:
            sum+=coin_gave
            due-=coin_gave
    print(f"Change Owed: {sum-50}")


main()
