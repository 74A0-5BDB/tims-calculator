def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


if __name__ == "__main__":
    print("Simple Calculator")
    print("  2 + 3 =", add(2, 3))
    print("  9 - 4 =", subtract(9, 4))
    print("  3 * 7 =", multiply(3, 7))
    print(" 10 / 2 =", divide(10, 2))
