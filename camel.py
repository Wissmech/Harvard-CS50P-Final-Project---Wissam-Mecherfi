

def main():
    camelCase = input("camelCase: ")
    i = 0
    snake_case = []
    while i<len(camelCase):
        if camelCase[i].isupper():
            snake_case.append("_")
            snake_case.append(camelCase[i].lower())
        else:
            snake_case.append(camelCase[i])
        i+=1
    print("snake_case: ","".join(snake_case))

main()

