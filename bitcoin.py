
import sys
import requests


def main():
    try:
        num = float(sys.argv[1])
        price = get_price()
        amount = num*price
        print(f"${amount:,.4f}")
        return
    except ValueError:
        print(sys.argv[1])
        print("Command-line argument is not a number")
        sys.exit()
    except IndexError:
        print("Missing command-line argument")
        sys.exit()


def get_price():
    try:
        price = requests.get(" https://api.coindesk.com/v1/bpi/currentprice.json")
        price = price.json()
        price_usd = float(price["bpi"]["USD"]["rate_float"])
        return price_usd
    except requests.RequestException:
        sys.exit()

main()
