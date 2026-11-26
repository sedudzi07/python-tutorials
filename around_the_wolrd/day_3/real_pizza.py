print("WELCOME TO PYTHON PIZZA DELIVERIES")

bill = 0

size = input("enter the pizza size you want. S, M, or L:\n")

pepperoni = input("Do you want pepperoni?\n Y or N:")

extra_cheese = input("Do you want extra cheeze?\n Y or N:")

if size == 'S':
    bill += 15
elif size == 'M':
    bill += 20
elif size == 'L':
    bill += 25
else:
    print("You have entered a wrong input")
    size = input("enter the pizza size you want. S, M, L:\n")


if pepperoni == 'Y':
    if size == 'S':
        bill += 2
    else:
        bill += 3

if extra_cheese == 'Y':
    bill +=1

print(f"Your total bill is ${bill} ")




