# Task 2: Simple calculator
def calculate(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            return "Error: Division by zero is not allowed."
        return a / b
    else:
        return "Error: Invalid operator. Use +, -, * or /."

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")

result = calculate(num1, num2, op)
print("Result:", result)
