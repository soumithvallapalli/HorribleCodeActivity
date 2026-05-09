
def add(num1: float, num2: float) -> float:
    """Returns the sum of two numbers."""
    return num1 + num2


def subtract(num1: float, num2: float) -> float:
    """Returns the difference between two numbers."""
    return num1 - num2


def multiply(num1: float, num2: float) -> float:
    """Returns the product of two numbers."""
    return num1 * num2


def main():
    """Main function to demonstrate the calculator."""
    # We only write the input logic once (DRY)
    n1 = float(input("Enter first number: "))
    n2 = float(input("Enter second number: "))

    # Using simple logic (KISS)
    print(f"Addition: {add(n1, n2)}")
    print(f"Subtraction: {subtract(n1, n2)}")
    print(f"Multiplication: {multiply(n1, n2)}")


if __name__ == "__main__":
    main()
