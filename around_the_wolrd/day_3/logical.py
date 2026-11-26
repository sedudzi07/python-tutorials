print("Welcome to the rollercoster")

height = int(input("What is your height in cm:\n"))
bill = 0

if (height >= 120 ):
    print("You can ride the rollercoster.")
    age = int(input("Enter your age:\n"))

    if age <= 12:
        bill = 5
        print("Child tickets are $5")
    elif 12<age<18:
        bill = 7
        print("Youth tickets are $7")

    elif 45 <= age <= 55:
       
        print("Everything is gonna be okay. Have a free ride on us!")
    
    else:
        bill = 12
        print("Adult tickets are$12")

    take_photo = input("Do you want to take a photo?\n Type y for Yes and n for No: ")

    if take_photo == 'y':
        # add 3 dollars to thier bill
        bill += 3
        print(f"Your total bill is ${bill}")
    if take_photo == 'n':
        bill += 0
        print(f" Your total bill is ${bill}")

else:
    print("Sorry, grow taller and then you can ride")




