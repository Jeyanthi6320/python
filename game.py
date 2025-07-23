#stone, paper, scissor game

import random
choice = ["stone", "paper", "scissors"]

while True:
    user = input("Choose your option(stone, paper, scissors ): ")
    comp = random.choice(choice)
    print(f"Computer option: {comp}")
    if user == comp:
        print("Tie!")
        break
    elif (user == "stone" and comp == "scissors"):
         print("You Win!") 
         continue
    elif (user == "paper" and comp == "stone") :
         print("You Win!")
         continue
    elif(user == "scissors" and comp == "paper"):
        print("You Win!")
        continue
    else:
        print("computer win!!")

