# Practice Exercises





# Today's Homework (AI/ML Preparation)

# Build a Student Profile Program that:

# Asks for the user's name, age, height, weight, and favorite programming language.
# Converts numeric inputs to the correct data types.
# Prints all the information using f-strings in a neat format.
# Adds comments explaining each section of the code.



name = input("enter your name:")
age = int(input("enter your age:"))
height = float(input("enter your height"))
weight = float(input("enter your weight"))
fav_lang = input("enter your favourite programing language:")

print(f"my name is: {name}, my age is {age}, my height is{height}, my weight is{weight}, my faourate programing language is {fav_lang}")

# Try these without looking at the solutions:

# Create variables for your name, age, and country, then print them.
# Ask the user for their favorite programming language and display it.
# Ask the user for two numbers and print their sum.
# Convert a float (e.g., 99.75) to an integer and print the result.

# Write a program that asks for a user's name and age, then prints:

# Hello Meet! Next year you will be 29 years old.

# Use type() to print the type of each of these:

# 42
# 3.14
# "Python"
# True
# None

print(type(42))
print(type(3.14))
print(type("python"))
print(type(True))
print(type(None))

User_name = input("enter your name:")
user_age = int(input("enter your age:"))
print(f"user name is: {User_name} and user's age is {user_age}")
print(f"hello {User_name} next year you will be {user_age + 1} year old")

name = "meet"
age = 28
country = "India"

print(f"my name is: {name}, my age is: {age}, my country is: {country}")

fav_prog_lang = input("enter your favourite programing language:")
print(f"my favourite programing language is: {fav_prog_lang}")

number1 = int(input("enter 1st number:"))
number2 = int(input("enter 2nd number:"))

sum = (number1 + number2)
print("sum is", sum)

flot_num = 99.75
flot_to_int = int(flot_num)
print(flot_to_int)




