try:
    a = int(input("Enter number: "))
    print(10 / a)
except (ZeroDivisionError, ValueError):
    print("Error occurred")