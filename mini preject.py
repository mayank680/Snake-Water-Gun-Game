import random

mapping1 = {1: "snake", -1: "water", 0: "gun" }
mapping2 = {"snake": 1, "water": -1, "gun": 0 }
    
while True:
    computer =  random.choice([1,-1,0,exit]) # computer choice

    user = (input("enter the user choice in letter(snake , water , gun or exit): ")).lower()
    if user == "exit":
        print("game exited")
        break
    user = mapping2.get(user)
    print("computer choice is: ", computer)
    if (computer == user):
        print("tie")
    elif (computer == 1 and user == -1):
        print("you win")
    elif (computer == 0 and user == 1):
        print("you lose")
    elif (computer == -1 and user == 0):
        print("you lose")
    elif( computer == 0 and user == -1):
        print("you win")
    elif (computer == 1 and user == -1):
        print("you lose")
    elif (computer == -1 and user == 1):
        print("you win")
    else:
        print("invalid input")



