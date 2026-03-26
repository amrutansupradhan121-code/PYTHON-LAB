while True:
    try:
        n = int(input("Enter integer: "))
        break
    except ValueError:
        print("Try again")

print("You entered:", n)