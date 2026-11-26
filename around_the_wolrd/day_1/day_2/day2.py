# print("hello"[3])

#  integer = whole number
# print(123 +456)

#  float = floating point number(decimals)
# print(4.56)

#  boolean
# print(True)
# print(False)
# #type checking
# print(type(123))
# print(type(1.12))
# print(type("hello"))
# print(type(False))

# user_name = input("enter your name:\n")
# name_length = str(len(user_name))
# print("the number of letters in your name is: " + name_length )


bill = float(input("Enter the bill: \n"))

tip = int(input("Enter the tip you wan to give? 10, 20, 30\n" ))
real_tip = tip/100 * bill

real_bill = real_tip + bill

people = int(input("Enter the number of peolr that will split the bill\n"))

each_person = real_bill / people
each_person = round(each_person, 2)

print(f"The bill for each person is {each_person}")