
import emoji

data = emoji.EMOJI_DATA

def main():
    sentence = input("Input: ")
    print(f"{emoji.emojize(sentence,language = 'alias')}")


main()

