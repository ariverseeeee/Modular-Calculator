def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return the subtraction between two numbers."""
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


def divide(a, b):
    """Return the quotient of two numbers."""
    return a / b


def main():
    """Run the calculator application."""

    while True:
        print("\n=== MODULAR CALCULATOR ===")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice < 1 or choice > 5:
                print("Enter a number between 1 and 5.")
                continue

            if choice == 5:
                print("Exiting application...")
                break

            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == 1:
                result = add(a, b)
                print("Sum:", result)

            elif choice == 2:
                result = subtract(a, b)
                print("Difference:", result)

            elif choice == 3:
                result = multiply(a, b)
                print("Product:", result)

            elif choice == 4:
                result = divide(a, b)
                print("Quotient:", result)

        except ValueError:
            print("Enter a valid number!")

        except ZeroDivisionError:
            print("Cannot divide by zero!")
