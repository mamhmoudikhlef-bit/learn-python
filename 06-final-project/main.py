while True:
    op = input("Enter operation (+, -, *, /) or 'q' to quit: ").strip().lower()

    if op in ("q", "quit", "exit"):
        print("Goodbye!")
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
