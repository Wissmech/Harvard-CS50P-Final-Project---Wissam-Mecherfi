
import sys
import os
from PIL import Image,ImageOps


def main():
    file1 = sys.argv[1]
    file2 = sys.argv[2]
    shirt = "shirt.png"
    if not is_error(file1,file2):
        img1 = Image.open(file1)
        img_shirt = Image.open(shirt)
        size = img_shirt.size
        img1 = ImageOps.fit(img1,size,method = Image.BICUBIC, bleed = 0.0 ,centering = (0.5,0.5))
        img1.paste(img_shirt, img_shirt)
        img1.save(file2)
        return file2


def is_error(file1,file2):
    try:
        if len(sys.argv) < 2:
            raise ValueError("Too few command-line arguments")

        elif len(sys.argv) > 3:
            raise ValueError("Too many command-line arguments")

        extension1 = os.path.splitext(file1)[1]
        extension2 = os.path.splitext(file2)[1]
        print(extension1)

        if not os.path.exists(file1):
            raise ValueError("Input does not exist")

        elif extension1 not in [".png",".jpg",".jpeg"] or extension2 not in [".png",".jpg",".jpeg"]:
            raise ValueError("Invalid output")

        elif extension1 != extension2:
            raise ValueError("Input and output have different extensions")

    except ValueError as e:
        sys.exit(e)

    return False


main()
