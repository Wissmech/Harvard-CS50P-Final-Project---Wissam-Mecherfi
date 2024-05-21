

def main()
    eq  = input("Expression: ")
    op_used = eq[2]
    match op_used:
        case "+":
            result = eq[0]+eq[4]
            print(f"{result:.1f}")
        case "-":
            result = eq[0]+eq[4]
            print(f"{result:.1f}")
        case "/":
            result = eq[0]/eq[4]
            print(f"{result:.1f}")
        case "*":
            result = eq[0]*eq[4]
            print(f"{result:.1f}")
