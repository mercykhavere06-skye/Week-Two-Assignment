# This program acts as a basic calculator.
# It prompts the user for two numbers and an operation, then prints the result.

# Step 1: Get the first number from the user.
# The input() function gets a string, so we convert it to a float for calculations.
try:
    num1 = float(input("Enter the first number: "))
except ValueError:
    print("Invalid input. Please enter a valid number.")
    exit()

# Step 2: Get the mathematical operation from the user.
operation = input("Enter an operation (+, -, *, /): ")

# Step 3: Get the second number from the user.
try:
    num2 = float(input("Enter the second number: "))
except ValueError:
    print("Invalid input. Please enter a valid number.")
    exit()

# Step 4: Perform the correct calculation based on the operation provided.
if operation == '+':
    result = num1 + num2
elif operation == '-':
    result = num1 - num2
elif operation == '*':
    result = num1 * num2
elif operation == '/':
    if num2 == 0:
        print("Error: Cannot divide by zero.")
    else:
        result = num1 / num2
else:
    print("Invalid operation. Please enter one of the following: +, -, *, or /.")
    # Exit the program if the operation is invalid
    exit()

# Step 5: Print the result in the format requested by the assignment.
print(f"{num1} {operation} {num2} = {result}")