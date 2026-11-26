print("WELCOME TO THE TREASURE ISLAND GAME\nFIND THE THE TREASURE AND ESCPAE THE ISALND SAFELTY")

print("You arrive on a mysterious Isaland with a treasure map. Ahead of you are two paths.")
direction = input("What direction do you want to?\n'left' for forest or 'right' for a beautiful beach?\n")
if direction == 'left':

    print("You have encounter a deep river blocking your way")
    decision1 = input("'S' for swim 'W' for wait for a boat\n")
    if decision1 == 'S':
        print("Game over\nYou have been swallowed by a shark")
    elif decision1 == 'W':
        print("A fisherman arrives with a boat and offer you a ride\nAfter crossing the river you meet an old man who claims to know where the treasure is")
        decision2 = input("'T' to trust him or 'I' to ignore him\n")
        if decision2 == 'T':
            print("he gives you a secrete clue\nThen he later kidnapped you\nGame over")
        elif decision2 == 'I':
            print("you continue alone and discover an old cave\nInside the cave, you discover an ancient treasure chest")
            decision3 = input("'E' to enter or 'C' to continue walking\n")
            if decision3 == 'E':
                print("you find three mysterious keys\nGolden key\nSliver key\nBronze key")
                print("after opening the chest.\nYOU WON")

            elif decision3 == 'C':
                print("You have been trapped")
                print("GAME OVER")

else:
    print("GAME OVER")





