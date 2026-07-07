# Homework
# Write five programs using if, elif, and else.
# Print numbers from 1 to 100 using both for and while.
# Solve:
# Number Guessing Game
# Multiplication Table Generator
# Prime Number Checker
# Solve LeetCode:
# Two Sum
# Valid Anagram


#if program practice

#grade calculator

# --------------------------------------------

# grade = int(input("enter grade between 0-100 which you got:"))

# if grade >= 90:
#     print("you got A grade!")
# elif grade >=80 and grade < 90:
#     print("you got grade B")
# elif grade >=70 and grade < 80:
#     print("you got grade C")
# elif grade >=60 and grade < 70:
#     print("you got grade D")
# else:
#     print("you failed exam")



# --------------------------------------------------

# 2. Age Category Checker
# Problem

# Ask the user for their age.

# Print:

# Child
# Teenager
# Adult
# Senior Citizen

# Hint: Think about age ranges (e.g., 0–12, 13–19, etc.).


# -------------------------------------------------

# age = int(input("enter your age:"))

# if age in range(0,13):
#     print("You are child!")
# elif age in range(13,20):
#     print("You are teenager!")
# elif age in range(20,70):
#     print("You are Adult!")
# else:
#     print("You are senior Citizen")



# ----------------------------------------------------------

# 3. Largest of Three Numbers
# Problem

# Ask the user to enter three numbers.

# Print the largest number.

# Hint: Compare one number with the other two using and.

# num1 = int(input("Enter the first number1:"))
# num2 = int(input("Enter the first number2:"))
# num3 = int(input("Enter the first number3:"))

# if num1 > num2 and num1 > num3:
#     print("number 1 is largest!")
# elif num1 < num2 and num3 < num2:
#     print("number 2 is largest!")
# else:
#     print("number 3 is largest!")


# 4. BMI Category Checker
# Problem

# Ask the user for:

# Weight (kg)
# Height (m)

# Calculate:

# BMI = Weight / (Height × Height)

# Print:

# Underweight
# Normal
# Overweight
# Obese

# Hint: First calculate BMI, then use if/elif to classify it.

# ------------------------------------------------

# weight = float(input("Please enter your weight:"))
# height = float(input("Please enter your height:"))

# BMI = weight / (height * height)
# print(BMI)
# BMI = 34.1

# if BMI < 18.5:
#     print("Underweight")
# elif BMI >= 18.5 and BMI <= 24.9:
#     print("Normal weight")
# elif BMI >= 25.0 and BMI <= 29.9:
#     print("Overweight")
# elif BMI >= 30.0:
#     print("Obese")


# ------------------------------------------------


# TASK 2: Print numbers from 1 to 100 using both for and while.


# here is for loop

# for i in range(1,101):
#     print(i)

#now with while loop

# i = 1

# while i <= 100:
#     print(i)
#     i += 1

# -------------------------------------------

# Practice Projects
# 1. Number Guessing Game
# Logic
# Store a secret number.
# Ask the user to guess.
# Compare the guess with the secret number.
# Print:
# "Correct"
# "Too High"
# "Too Low"

# Challenge: Improve it using a while loop so the user keeps guessing until correct.


# secret_number = 89


# while True:
#     guess = int(input("Guess your number:"))

#     if guess == secret_number:
#         print("Correct!")
#         break
#     elif guess > secret_number:
#         print("Too High!")
#     else:
#         print("Too Low!")


# 2. Multiplication Table Generator

# Input:

# 5

# Output:

# 5 x 1 = 5
# 5 x 2 = 10
# ...
# 5 x 10 = 50

# Use a for loop.


number = int(input("Please enter number"))


