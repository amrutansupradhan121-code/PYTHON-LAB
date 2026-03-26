try:
    n = int(input("Enter integer: "))
    print("Valid input:", n)
except ValueError:
    print("Invalid integer")