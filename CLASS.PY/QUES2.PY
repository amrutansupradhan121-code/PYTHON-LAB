import random
num=int(input("enter your number:"))
while True:
    roll=random.randint(1,6)
    print("rolled",roll)
    if roll==num:
        print("you win the game")
        break
else:
 print("try again.....")