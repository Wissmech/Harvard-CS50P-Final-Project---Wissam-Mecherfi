
import emoji

data = emoji.EMOJI_DATA

def main():
    sentence = input("Input: ").split(":")
    for emoji,code in data.items():
        name = code["en"]
        if sentence[1] == name or sentence[1] == name.replace("_",""):
            sentence[1] = emoji
            print("".join(sentence))
            return


main()

