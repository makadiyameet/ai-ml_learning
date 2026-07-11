# Day 2: Conditions & Loops
# Topics to Learn
# 1. Conditional Statements
# if
# elif
# else
# 2. Loops
# for
# while

# These concepts allow your programs to make decisions and repeat tasks.


# Part 1: if
# What is if?

# if lets your program execute a block of code only if a condition is true.

# syntex


# Example:

age = 20

if age >= 18:
    print("You can vote.")

# Part 2: if...else

# When there are only two possible outcomes.

age = 16

if age >= 18:
    print("Eligible")
else:
    print("Not Eligible")

# Part 3: if...elif...else

# When there are multiple conditions.

# Example:

marks = 85

if marks >= 90:
    print("Grade A")

elif marks >= 75:
    print("Grade B")

elif marks >= 50:
    print("Grade C")

else:
    print("Fail")


# Logical Operators

# Sometimes you combine conditions.

# and
# or
# not

# Example:

age = 22
country = "Germany"

if age >= 18 and country == "Germany":
    print("Eligible")

# Part 4: for Loop

# A for loop repeats code a fixed number of times or iterates over a collection.

# Example:

# for i in range(5):
#     print(i)

# range(5)


# Part 5: while Loop

# A while loop repeats as long as the condition is true.

# Example:

count = 1

while count <= 5:
    print(count)
    count += 1


# Difference Between for and while
# for	---->   while
# Known number of repetitions  --->	Unknown number of repetitions
# Uses range() or iterables --->	Uses a condition
# Less chance of infinite loops   --->	 Can become infinite if the condition never changes


# Practice Projects
# 1. Number Guessing Game
# Logic
# 1. Store a secret number.
# 2. Ask the user to guess.
# 3. Compare the guess with the secret number.
# 4. Print:
#   "Correct"
#   "Too High"
#   "Too Low"

# Challenge: Improve it using a while loop so the user keeps guessing until correct.

# 2. Multiplication Table Generator

# Input:
5
# Output:

# 5 x 1 = 5
# 5 x 2 = 10
# ...
# 5 x 10 = 50

# Use a for loop.

# 3. Prime Number Checker
# Logic
# 1. Take a number.
# 2. Check if it is divisible by any number from 2 to number - 1.
# 3. If divisible, it's not prime.
# 4. Otherwise, it's prime.

# DSA
# Problem 1: Two Sum

# Since you solved it yesterday, today try both:

# Brute Force (O(n²))
# Hash Map (O(n))

# Explain the logic yourself before coding.


# Problem 2: Valid Anagram
# Problem

# Given two strings:

# listen
# silent

# Output:

# True

# Given:

# hello
# world

# Output:

# False
# Beginner Logic

# Two words are anagrams if they contain the same characters with the same frequency, just in a different order.

# One simple approach:

# Convert both strings to lowercase.
# Sort the characters in each string.
# Compare the sorted results.
# If they match, the strings are anagrams.