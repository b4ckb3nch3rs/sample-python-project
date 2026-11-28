# Calculator
"""
A simple calculator program that performs basic arithmetic operations:
addition, subtraction, multiplication, and division.
"""
import pytest

def add(a, b):
    """Add two numbers"""
    return a + b
def subtract(a, b):
    """Subtract two numbers"""
    return a - b
def multiply(a, b):
    """Multiply two numbers"""
    return a * b
def divide(a, b):
    """Divide two numbers"""
    if b == 0:
        print(b)
        raise ValueError("Cannot divide by zero")
    return a / b

def main():
    """Main function to run the calculator"""
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    choice = input("Enter choice (1/2/3/4): ")

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == '1':
        print(add(num1, num2))
    elif choice == '2':
        print(subtract(num1, num2))
    elif choice == '3':
        print(multiply(num1, num2))
    elif choice == '4':
        print(divide(num1, num2))
    else:
        print("Invalid input")

# Write tests for pytest
def test_add():
    """Test addition"""
    assert add(2, 3) == 5
    assert add(-2, 3) == 1
    assert add(0, 0) == 0

def test_subtract():
    """Test subtraction"""
    assert subtract(5, 3) == 2
    assert subtract(3, 5) == -2
    assert subtract(0, 0) == 0

def test_multiply():
    """Test multiplication"""
    assert multiply(2, 3) == 6
    assert multiply(-2, 3) == -6
    assert multiply(0, 5) == 0

def test_divide():
    """Test division"""
    assert divide(6, 3) == 2
    assert divide(-6, 3) == -2
    assert divide(0, 5) == 0

def test_divide_by_zero():
    """Test division by zero"""
    with pytest.raises(ValueError):
        divide(6, 0)

if __name__ == "__main__":
    main()
