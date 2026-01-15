import numpy as np

# print("Hello World!\n")

# This is a comment in python
# how to write multiline comments in python
# we use triple quotes
"""
This is a multiline comment
"""
# how to print line break in python
# we use \n

# print("Hello World! by Javeedishaq\n")
# print("math.floor(3.6):")
# print(math.floor(3.6))
# print(math.ceil(3.6))
# print("\n")
# print(math.sqrt(3.6))
# print("\n")
# print(math.pow(3, 2))

# variables in Python
# we don't need to declare the type of the variable

# integer = 10
# float = 10.0
# string = "Hello"
# boolean = True

# print(type(integer))
# print(type(float))
# print(type(string))
# print(type(boolean))

# functions in Python

# str1 = "Hello"
# str2 = "World"

# print(str1.upper() + " " + str2)


# List and List methods

# list1 = [1, 2, 3, 4, 5, "Hello"]
# list2 = [6, 7, 8, 9, 10]

# print(list1 + list2)

# print(list1.append(6))
# print(list1)

# Tuple and Tuple methods

# tuple1 = (1, 2, 3, 4, 5, "Hello")
# tuple2 = (6, 7, 8, 9, 10)

# print(tuple1 + tuple2)

# print(tuple1.count(1))
# print(tuple1.index("Hello"))

# print(type(tuple1))

# Dictionary and Dictionary methods

# dict1 = {"name": "Javeedishaq", "age": 20, "city": "Karachi"}

# print(dict1.keys())
# print(dict1.values())
# print(dict1.items())

# print(type(dict1))

# print(dict1.get("name"))
# print(dict1.get("age"))
# print(dict1.get("city"))

# print(dict1.pop("name"))
# print(dict1)


# Sets and Sets methods

# set1 = {1, 2, 3, 4, 5, "Hello"}
# set2 = {6, 7, 8, 9, 10}

# print(set1.union(set2))
# print(set1.intersection(set2))
# print(set1.difference(set2))
# print(set1.symmetric_difference(set2))

# print(type(set1))

# userInputNumber = int(input("Enter a number: "))
# print(userInputNumber)
# print(type(userInputNumber))
# try:
#     if userInputNumber > 4:
#         print("Greater than 4")
#     else:
#         print("Less than 4")
# except Exception as e:
#     print(e)

# loops in Python

# for loop

# for i in range(10):
#     print(i)

# for j in range(10):
#     print(j + 1)
# # while loop

# i = 0
# while i < 10:
#     print(i)
#     i += 1

# functions in Python


# def add(a, b):
#     return a + b


# print(add(1, 2))


# def subtractFunction(a, b):
#     return a - b


# print(subtractFunction(5, 2))

# try catch in Python

# try:
#     print(1 / 0)
# except Exception as e:
#     print(e)

# f = open("one.txt", "w")
# f.write("Hello")
# f.close()


np_height = np.array([1, 2, 3, 4, 5])
np_weight = np.array([1, 2, 3, 4, 5])

print(np_height)
