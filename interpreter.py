

def main():
    eq  = input("Expression: ").split(" ")
    op_used = eq[1]
    match op_used:
        case "+":
            result = float(eq[0])+float(eq[2])
            print(f"{result:.1f}")
        case "-":
            result = float(eq[0])-float(eq[2])
            print(f"{result:.1f}")
        case "/":
            result = float(eq[0])/float(eq[2])
            print(f"{result:.1f}")
        case "*":
            result = float(eq[0])*float(eq[2])
            print(f"{result:.1f}")


main()
