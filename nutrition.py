

def main():
    fruit = input("Item: ").strip().lower()
    fruit_list = {"apple" : 130, "banana" : 110, "grapefruit" : 60, "honeydew melon" : 50, "lemon" : 15, "nectarine" : 60, "peach" : 60, "pineapple" : 50 , "strawberries" : 50, "tangerine" : 50, "watermelon" : 80, "pear" : 100, "orange" : 80 , "avocado" : 50 , "cantaloupe" : 50, "grapes" : 90, "kiwifruit" : 90 , "lime" : 20, "plums" : 70, "sweet cherries" : 100, "watermelon" : 80}
    if fruit in fruit_list.keys(): print("Calories:", fruit_list[fruit])

main()
