"""
Smart Calculator - Mini Version
A fast, accurate command-line calculator.
"""


def calculate(num1, operator, num2):
    """Perform the calculation and return the result."""
    if operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    elif operator == '/':
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return num1 / num2
    elif operator == '%':
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return num1 % num2
    elif operator == '**':
        return num1 ** num2
    else:
        raise ValueError(f"Unknown operator '{operator}'. Use +, -, *, /, %, or **.")


def get_number(prompt, allow_quit=False):
    """Keep asking until the user gives a valid number.

    If allow_quit is True, typing 'q' returns None instead of a number,
    signaling the caller that the user wants to quit.
    """
    while True:
        value = input(prompt).strip()
        if allow_quit and value.lower() == 'q':
            return None
        try:
            return float(value)
        except ValueError:
            print("That's not a valid number. Try again.")


def main():
    print("=== Smart Calculator ===")
    print("Operators supported: + - * / % **")
    print("Type 'q' at any time to quit.\n")

    while True:
        num1 = get_number("Enter first number (or 'q' to quit): ", allow_quit=True)
        if num1 is None:
            break

        operator = input("Enter operator (+, -, *, /, %, **): ").strip()

        if operator.lower() == 'q':
            break

        num2 = get_number("Enter second number: ")

        try:
            result = calculate(num1, operator, num2)
            print(f"Result: {result}\n")
        except (ValueError, ZeroDivisionError) as e:
            print(f"Error: {e}\n")

        again = input("Calculate again? (y/n): ").strip().lower()
        if again != 'y':
            break

    print("Goodbye!")


if __name__ == "__main__":
    main()