

def main():
    name = input("File name ")
    ext = "." + name.split(".")[-1].lower()

    if ext in [".gif",".jpeg",".png"]:
        print(f"image/{ext}")

    elif ext == ".jpg":
        print("image/jpeg")

    elif ext in [".pdf",".zip"]:
        print(f"application/{ext}")

    elif ext == ".txt":
        print("text/plain")

    else:
        print("application/octet-stream")

main()


