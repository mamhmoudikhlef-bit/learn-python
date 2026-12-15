while True:
    print("\nChoose an operation: +, -, *, / (or q to quit)")
    op = input("Operation: ").strip()

    if op == "q":
        break

    if op not in ("+", "-", "*", "/"):
        print("Invalid operation")
        continue

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if op == "+":
        print("Result:", a + b)
    elif op == "-":
        print("Result:", a - b)
    elif op == "*":
        print("Result:", a * b)
    elif op == "/":
        if b == 0:
            print("Cannot divide by zero")
        else:
            print("Result:", a / b)
