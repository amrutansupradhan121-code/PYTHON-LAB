correct_pin="1235"
attempts=0
max_attempts=3
while attempts< max_attempts:
    entered_pin=int(input("enter you pin:"))
    if entered_pin==correct_pin:
        print("access granted")
        break
    else:
        attempts +=1
        print("incorrect pin:")
        if attempts<max_attempts:
            print("attempts remaining",{max_attempts-attempts})
    if attempts==max_attempts:
        print("account locked,too many incorrect attempts")