#[1]#even/odd cheacker

#method 1

number = int(input("Enter a number: "))

print(["Even", "Odd"][number % 2])

#method 2

num = int(input("Enter a number: "))
result = {0:"Even" , 1:"Odd"}
print(result[num % 2])


#[2]Temperature converter

# celcious = int(input("Enter temp in celcious:"))

# Fahrenheit = (celcious * 9 / 5) + 32

# print(f"celcious to fahrenheit: {Fahrenheit}")

#Fahrenheit → Celsius

fahrenheit = int(input("Enter temp in fahrenheit:"))

Celsius = (fahrenheit - 32) * 5 / 9

print(f"fahrenheit to celcious: {Celsius}")


#[3] simple calculator

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    result = num1 + num2
    print(f"rerult={result}")

elif operator == "-":
    result = num1 - num2
    print(f"result={result}")

elif operator == "*":
    result = num1 * num2
    print(f"result={result}")

elif operator == "/":
    if result == 0:
        print(f"Error! Division by zero is not allowed.")
    else:
        result == num1 / num2
        print(f"Result={result}")

else:
    print("Invalid operator")