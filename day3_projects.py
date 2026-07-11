# Project 1: BMI Calculator
# Hint

# Create a function:

# calculate_bmi(weight, height)

# Inside the function:

# Calculate BMI
# Return the BMI

# Then create another function:

# bmi_category(bmi)

# This function returns:

# Underweight
# Normal
# Overweight
# Obese

# Finally:

# Ask the user for weight and height.
# Call both functions.
# Print the BMI and category.


def calculate_bmi(weight,height):
    bmi = weight / (height ** 2)
    return bmi

def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    
    elif bmi < 25:
        return "Normal"
    
    elif bmi < 30:
        return "Overweight"
    
    else:
        return "Obese"
    
weight = float(input("Enter your weight (kg): "))
height = float(input("Enter your height (m): "))

bmi = calculate_bmi(weight, height)

category = bmi_category(bmi)

print(f"\nYour BMI is: {bmi:.2f}")
print(f"Category: {category}")



# Project 2: Age Calculator
# Hint

# Create a function:

# calculate_age(birth_year)

# Subtract the birth year from the current year.

# Return the age.

