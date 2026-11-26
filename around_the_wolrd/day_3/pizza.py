print("WELCOME TO PYTHON PIZZA DELIVERIES")
bill = 0
pizza_size = input("What size pizza do you want? S, M, or L:\n")
if pizza_size == 'S':
    bill += 15
    pepperoni = input('Do you want pepperoni on your pizza? Y or N\n')
    if pepperoni == 'Y':
        bill += 2

elif pizza_size == 'M':
    bill += 20
    pepperoni = input('Do you want pepperoni on your pizza? Y or N\n')
    if pepperoni == 'Y':
        bill += 3
        
elif pizza_size == 'L':
    bill += 25
    pepperoni = input('Do you want pepperoni on your pizza? Y or N\n')
    if pepperoni == 'Y':
        bill += 3
else:
    print("You entered a wrong input")
extra_cheese = input("Do you want extra cheese on your pizza? Y or N\n")
if extra_cheese == 'Y':
    bill += 1

print(f"Your total bill is ${bill}")