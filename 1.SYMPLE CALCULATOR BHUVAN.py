
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero!"
    return a / b


while True:
    print("\n--------------SIMPLE CALCULATOR----------------")
    print("CHOOSE THE OPERATION TO BE PERFORMED")
    print("1. ADD")
    print("2. SUBTRACT")
    print("3. MULTIPLY")
    print("4. DIVIDE")
    print("5. EXIT")

    choice = input("Enter your choice (1-5): ")

    if choice == '5':
        print("Exiting Calculator. Goodbye!")
        break

    if choice in ['1', '2', '3', '4']:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == '1':
            print(f"ADDITION OF {num1} & {num2} IS:", add(num1, num2))

        elif choice == '2':
            print(f"SUBTRACTION OF {num1} & {num2} IS:", subtract(num1, num2))

        elif choice == '3':
            print(f"MULTIPLICATION OF {num1} & {num2} IS:", multiply(num1, num2))

        elif choice == '4':
            print(f"DIVISION OF {num1} & {num2} IS:", divide(num1, num2))

    else:
        print("Invalid choice! Please select between 1 and 5.")
