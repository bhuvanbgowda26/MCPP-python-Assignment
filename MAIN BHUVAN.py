import mymath

while True:

    print("\n----- MATHEMATICAL OPERATIONS -----")
    print("1. Factorial")
    print("2. Check Prime Number")
    print("3. Reverse Number")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "4":
        print("Program Exited.")
        break

    elif choice in ["1", "2", "3"]:

        num = int(input("Enter a number: "))

        if choice == "1":

            result = mymath.factorial(num)

            if result is None:
                print("Factorial is not defined for negative numbers.")
            else:
                print("Factorial:", result)

        elif choice == "2":

            if mymath.is_prime(num):
                print(num, "is a Prime Number.")
            else:
                print(num, "is not a Prime Number.")

        elif choice == "3":

            print("Reversed Number:", mymath.reverse_number(num))

    else:
        print("Invalid choice. Please select 1 to 4.")
