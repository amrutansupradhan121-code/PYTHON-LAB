def divide_list(lst):
    for n in lst:
        try:
            print(10 / n)
        except ZeroDivisionError:
            print("Cannot divide by zero")

nums = [2, 5, 0, 1]
divide_list(nums)