def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x / y

def simple_calculator():
    print("Simple Calculator")

    try:
        num1 = float(input("Enter first number: "))
        operator = input("Enter operator (+, -, *, /): ")
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input. Please enter numbers for calculations.")
        return

    if operator == '+':
        print(f"Result: {add(num1, num2)}")
    elif operator == '-':
        print(f"Result: {subtract(num1, num2)}")
    elif operator == '*':
        print(f"Result: {multiply(num1, num2)}")
    elif operator == '/':
        print(f"Result: {divide(num1, num2)}")
    else:
        print("Invalid operator. Please use +, -, *, or /.")

if __name__ == "__main__":
    simple_calculator()
