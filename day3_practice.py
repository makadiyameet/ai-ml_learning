# Day 3: Functions
# Learn
# def greet(name):
#     return f"Hello {name}"

# Topics:

# Parameters
# Return values
# Default arguments
# Practice

# Build:

# BMI calculator
# Age calculator
# Password strength checker
# DSA

# Practice:

# Palindrome
# Reverse String


# Function Syntax
# def function_name(parameters):
#     # code
#     return value

# Example:

# def greet(name):
#     print(f"Hello {name}")

# Breakdown:

# def         → Keyword to create a function

# greet       → Function name

# name        → Parameter

# :           → Start of function body

# print()     → Code inside function

# Calling a Function

# Creating a function doesn't run it.

# You must call it.

# def greet(name):
#     print(f"Hello {name}")

# greet("Meet")

# Output

# Hello Meet


def add(a, b):
    print(a + b)

add(10, 20)

def student(name, age):
    print(name)
    print(age)

student("Meet", 28)

# Return Values

# This is one of the most important concepts.

# print() vs return
# Using print()
# def add(a, b):
#     print(a + b)

# Output

# 30

# You see the result, but you can't reuse it.

def add(a, b):
    return a + b

result = add(10, 20)

print(result)


x = add(10,20)

y = x * 2

print(y)


# Default Arguments

# Sometimes a parameter has a default value.

# Example

# def greet(name="Guest"):
#     print(f"Hello {name}")

# Call

# greet()

# Output

# Hello Guest

# Call

# greet("Meet")

# Output

# Hello Meet


# Another Example
# def power(number, exponent=2):
#     return number ** exponent

# Call

# print(power(5))

# Output

# 25

# Call

# print(power(5,3))

# Output

# 125

def demo():
    x = 10
    print(x)

demo()

print(x)