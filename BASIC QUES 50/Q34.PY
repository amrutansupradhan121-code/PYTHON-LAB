text = input("Enter text: ")

with open("file.txt", "w") as f:
    f.write(text)