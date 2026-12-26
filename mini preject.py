import random

mapping1 = {1: "snake", -1: "water", 0: "gun"}
mapping2 = {"snake": 1, "water": -1, "gun": 0}

while True:
    computer = random.choice([1, -1, 0])  

    user_input = input("enter the user choice (snake, water, gun or exit): ").strip().lower()
    if user_input == "exit":
        print("game exited")
        break

    if user_input not in mapping2:
        print("invalid input")
        continue

    user = mapping2[user_input]
    print("computer choice is:", mapping1[computer])

    if computer == user:
        print("tie")
    elif computer == 1 and user == 0:    # snake vs gun
        print("you win")
    elif computer == 0 and user == 1:    # gun vs snake
        print("you lose")
    elif computer == -1 and user == 0:   # water vs gun
        print("you lose")
    elif computer == 0 and user == -1:   # gun vs water
        print("you win")
    elif computer == 1 and user == -1:   # snake vs water
        print("you lose")
    elif computer == -1 and user == 1:   # water vs snake
        print("you win")
