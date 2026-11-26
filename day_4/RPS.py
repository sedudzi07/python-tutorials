print("WELCOME TO THE ROCK PAPER SCISSORS GAME")

# rock = 0
# paper = 1
# scissors = 2
import random

human_choice = int(input("What do you choose?\n0 for Rock, 1 for Scissors, 2 for Paper\n "))
print(f"You have chosen {human_choice}")
com_choice = random.randint(0, 2)
print(f"The computer choose {com_choice}")      

if human_choice == 0 and com_choice == 2:
    print("You won")
elif human_choice == 2 and com_choice == 0:
    print("You have lost")
elif human_choice == 
    












