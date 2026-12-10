import sys
sys.path.append('.')
from module11_practice2 import calculations
from module11_practice2 import messages

def main():
    messages.show_title()

    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("Invalid input. Please enter number.")
        return

    print(f"\nSum: {calculations.add(num1, num2)}")
    print(f"Difference: {calculations.subtract(num1, num2)}")
    print(f"Product: {calculations.multiply(num1, num2)}")

    quotient = calculations.divide(num1, num2)
    print(f"Quotient: {quotient}")

    print()
    messages.show_goodbye()

if __name__ == '__main__':
    main()