while True:
    print("\n1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("0. Exit")

    choice = input("Choose an option (0-4): ").strip().lower()

    if choice in ("0", "q", "quit", "exit"):
        print("Exiting calculator.")
        break

    if choice not in ("1", "2", "3", "4"):
        print("Invalid option. Please choose from 0 to 4.")
        continue

    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
    except ValueError:
        print("Invalid number.")
        continue

    if choice == "1":
        print("Result:", a + b)
    elif choice == "2":
        print("Result:", a - b)
    elif choice == "3":
        print("Result:", a * b)
    elif choice == "4":
        if b == 0:
            print("Cannot divide by zero")
        else:
            print("Result:", a / b)
