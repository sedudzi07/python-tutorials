import random

# randdom_integer = random.randint(1 , 10)

 # print(randdom_integer)

# random_float = random.uniform(1, 10)
# print(random_float)

# number = random.randint(0, 1)
# print(number)
# if number == 1:
#     print("Heads")
# else:
#     print("Tails")

capital = ["Accra", "Kumasi", "Cape Coast", "Bolgatanga", "Ho", "Koforidua"]
# to add data to the list from the back
capital.append("Dambai")
# changing the data in a list
capital[1] = "Kumase"
# adding a list to the list
capital.extend(["Wa", "Akatsi", "Anyako", "Tsiame"])
# to insert
capital.insert(1, "Zongo")

print(capital)
# print(capitals[0])
# when you use a negative number, it takes data from the back of a list
# print(capitals[-1])


