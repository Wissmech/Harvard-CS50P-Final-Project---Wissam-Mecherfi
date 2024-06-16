
import emoji

data = emoji.EMOJI_DATA

def main():
    sentence = input("Input: ").split(":")
    for i in range(len(sentence)):
        for emoji,code in data.items():
            name = code["en"]
            if len(sentence[i])<=4:  #short instruction to avoid looping over all items just for "," or "!!!" ...
                break
            elif "".join([":"]+list(sentence[i])+[":"]) == name or "".join([":"]+list(sentence[i])+[":"]) == name.replace("_",""):
                sentence[i] = emoji
                break
    print("Output:","".join(sentence))
    return



main()

