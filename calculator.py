# === Simple Calculator (Menu Version) ===

import math   # for future upgrades like sqrt or power

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Cannot divide by zero"
    return x / y

# memory to store last answer
ans = 0.0

ans = None  # start with no previous answer

def get_number(prompt):
    global ans
    while True:
        text = input(prompt).strip().lower()
        if text == "ans":
            if isinstance(ans, (int, float)):
                return ans
            else:
                print("No previous answer yet — do one calculation first.")
                continue
        try:
            return float(text)
        except ValueError:
            print("Please type a valid number (e.g., 12, 3.5, -7) or 'ans'.")

def compute(choice, a, b):
    if choice in ("1", "+"):
        return add(a, b)
    elif choice in ("2", "-"):
        return subtract(a, b)
    elif choice in ("3", "*"):
        return multiply(a, b)
    elif choice in ("4", "/"):
        return divide(a, b)
    else:
        return "Invalid choice"


print("=== Simple Calculator ===")

while True:
    print("\nChoose an operation:")
    print("  1) Add (+)")
    print("  2) Subtract (-)")
    print("  3) Multiply (*)")
    print("  4) Divide (/)")
    print("  5) Exit")

    choice = input("Enter choice (1-5 or + - * /): ").strip()

    if choice in ("5", "exit", "quit"):
        print("Goodbye 👋")
        break

    if choice in ("1", "2", "3", "4", "+", "-", "*", "/"):
        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")
        result = compute(choice, a, b)

        result = compute(choice, a, b)

        # print once, and store to ans only if numeric
        if isinstance(result, (int, float)):
            print("Result:", round(result, 2))
            ans = result
        else:
            print("Result:", result)

    else:
        print("Invalid choice — pick 1-5 or a symbol.")

