def calculator(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0:
            return "Error: Division by zero"
        return a / b
    else:
        return "Invalid operator"


# Example usage
print("Addition:", calculator(10, 5, "+"))
print("Subtraction:", calculator(10, 5, "-"))
print("Multiplication:", calculator(10, 5, "*"))
print("Division:", calculator(10, 5, "/"))

print("Invalid operator:", calculator(10, 5, "%"))

print("Division by zero:", calculator(10, 0, "/"))