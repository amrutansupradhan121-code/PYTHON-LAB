try:
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    choice = input("Enter + - * / : ")

    if choice == "+":
        print(a + b)
    elif choice == "-":
        print(a - b)
    elif choice == "*":
        print(a * b)
    elif choice == "/":
        print(a / b)
except Exception as e:
    print("Error:", e)