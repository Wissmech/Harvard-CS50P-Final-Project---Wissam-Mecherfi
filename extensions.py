

def main():
    name = input("File name ")
    ext = name.split(".")[-1]
    if ext in [".gif",".jpg",".jpeg",".png"]:
        print(f"image/{ext}")
    elif ext in [".pdf",".txt",".zip"]:
        print(f"application/{ext}")
    else:
        print("application/octet-stream")

main()


