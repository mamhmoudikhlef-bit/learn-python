# Learn Python - Final Project (Interactive Calculator)

## How to Run
Run the interactive calculator in Codespaces or terminal:

    python3 06-final-project/main.py

## Features
- Interactive menu / operation selection (+, -, *, /, and exit option).
- Repeated calculations inside a loop until the user chooses to quit.
- Guard against division by zero (b == 0) without crashing.
- Handling for invalid menu/operation choices.

## Limitations
- Supports basic arithmetic operations (+, -, *, /) on two numbers at a time.
- Command-line text interface only.

## Test Cases Checked
- Addition, subtraction, multiplication, and division with valid numbers.
- Division by zero (prints a clear message instead of ZeroDivisionError).
- Invalid menu/operation input (rejected gracefully without crashing).
- Exiting the loop cleanly (0 / q / quit / exit).
