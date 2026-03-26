try:
    open("nofile.txt", "r")
except FileNotFoundError:
    print("File not found")