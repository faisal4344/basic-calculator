# Basic Calculator Program

# Ask for user input
num1 = float(input("Enter the first number: "))  # Get the first number from the user and convert to float
operation = input("Enter the operation (+, -, *, /): ")  # Get the operation from the user
num2 = float(input("Enter the second number: "))  # Get the second number from the user and convert to float

# Perform the operation
if operation == "+":  # If user chose addition
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")
elif operation == "-":  # If user chose subtraction
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")
elif operation == "*":  # If user chose multiplication
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")
elif operation == "/":  # If user chose division
    if num2 != 0:  # Make sure we are not dividing by zero
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")
    else:
        print("Error: Division by zero is not allowed.")  # Error message for division by zero
else:
    print("Invalid operation. Please enter +, -, * or /.")  # Error message for invalid operator input
