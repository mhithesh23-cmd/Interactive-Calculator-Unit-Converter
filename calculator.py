"""Basic arithmetic operations and interactive calculator."""


def calculate(first, operator, second):
    if operator == "+":
        return first + second
    if operator == "-":
        return first - second
    if operator == "*":
        return first * second
    if operator == "/":
        if second == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return first / second
    if operator == "%":
        if second == 0:
            raise ZeroDivisionError("Cannot calculate a remainder with zero.")
        return first % second
    raise ValueError("Unsupported operator.")


def run_calculator():
    print("\n--- Arithmetic Calculator ---")
    try:
        first = float(input("Enter the first number: "))
        operator = input("Choose an operation (+, -, *, /, %): ").strip()
        second = float(input("Enter the second number: "))
        result = calculate(first, operator, second)
        print(f"Result: {first:g} {operator} {second:g} = {result:g}")
    except ValueError as error:
        print(f"Input error: {error}")
    except ZeroDivisionError as error:
        print(f"Math error: {error}")
