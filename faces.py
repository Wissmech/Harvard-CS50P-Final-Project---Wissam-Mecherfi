

def main():
    answer = input("")
    print(convert(answer))

def convert(answer):
    text = answer.split(" ")
    for i in range(len(text)):
        match text[i]:
            case ":)":
                text[i] = "🙂"
            case ":(":
                text[i] = "🙁"
            case ":'(":
                text[i] = "😢"
            case "T_T":
                text[i] = "😭"
            case ":=(":
                text[i] = "😭"
            case "XD":
                text[i] = "😆"
            case ">:(":
                text[i] = "😠"
    return " ".join(text)




main()




