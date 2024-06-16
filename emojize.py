
import emoji

def main():
    data = emoji.EMOJI_DATA
    sentence = input("Input: ").split(":")
    for emoji,code in data.items():
        name = code["en"]
        if sentence[1] == name or sentence[1] == name.replace("_",""):
            sentence[1] = emoji
            print("".join(sentence))
            return


main()

